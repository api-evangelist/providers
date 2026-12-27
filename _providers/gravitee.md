---
access_model:
  confidence: medium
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
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: flavored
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
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: false
    oss_agent_tooling: true
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 30.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 416
  human_in_the_loop: 22
  name: Gravitee Agentic Access
  operation_count: 807
  slug: gravitee-agentic-access
  summary_line: 807 operations · 416 acting · 22 human-in-the-loop
api_count: 3
apis:
- description: Gravitee Cockpit is the multi-environment, multi-installation control plane for Gravitee. It centralizes management of multiple APIM and AM installations (dev, staging, prod, regions) into one console
  name: Gravitee Cockpit
  slug: gravitee-cockpit
- description: Gravitee Alert Engine (AE) is a real-time API monitoring solution that tracks performance, availability, errors, quota approach, and security events across all Gravitee gateways. It evaluates conditio
  name: Gravitee Alert Engine
  slug: gravitee-alert-engine
- description: Gravitee AI Agent Management brings the API management discipline to agentic AI ecosystems. It is delivered as an Enterprise add-on package and includes an LLM Proxy (model routing, prompt-token track
  name: Gravitee AI Agent Management
  slug: gravitee-ai-agent-management
- description: The Gravitee Kafka Gateway brings full API management discipline to Apache Kafka. It sits in front of one or more Kafka clusters and applies authentication mediation, ACLs, quotas, message filtering a
  name: Gravitee Kafka Gateway
  slug: gravitee-kafka-gateway
- description: The Gravitee Kubernetes Operator (GKO) is a Go-based Kubernetes operator that lets platform teams declare Gravitee APIs, applications, subscriptions, shared policy groups, and management contexts as K
  name: Gravitee Kubernetes Operator
  slug: gravitee-kubernetes-operator
- baseURL: https://documentation.gravitee.io/apim
  baseurl_source: declared
  description: Query analytics, time-series, and dashboards
  name: Gravitee Analytics API
  phrasing_intents:
  - id: queryApiSpecs
    intent: List API analytics specifications
    question: What API analytics specifications are available in my environment?
  - id: queryMeasures
    intent: Query analytics measures
    question: How do I get aggregated analytics measures for an environment?
  - id: queryFacets
    intent: Query analytics facets
    question: Can I facet analytics results by dimension in an environment?
  - id: queryTimeSeries
    intent: Query analytics time series
    question: How do I get time-series analytics for an environment?
  - id: listDashboards
    intent: List analytics dashboards
    question: Which analytics dashboards exist in an environment?
  - id: createDashboard
    intent: Create an analytics dashboard
    question: How do I create a new analytics dashboard in an environment?
  - id: getDashboard
    intent: Get an analytics dashboard
    question: How do I view one analytics dashboard in an environment?
  - id: updateDashboard
    intent: Update an analytics dashboard
    question: How do I change the settings of an existing analytics dashboard?
  phrasing_ops: 9
  slug: gravitee-analytics-api
- baseURL: https://documentation.gravitee.io/apim
  baseurl_source: declared
  description: Bundle one or more APIs into a publishable API product
  name: Gravitee API Products API
  phrasing_intents:
  - id: getApiProducts
    intent: List API products in an environment
    question: Which API products are published in my environment?
  - id: createApiProduct
    intent: Create an API product
    question: How do I bundle several APIs into one API product?
  - id: searchApiProducts
    intent: Search API products in an environment
    question: Can I search API products by name or description?
  - id: updateApiProduct
    intent: Update an API product
    question: Can I rename or change an existing API product?
  - id: deleteApiProduct
    intent: Delete an API product
    question: Can I remove an API product from an environment?
  phrasing_ops: 5
  slug: gravitee-api-products-api
- baseURL: https://documentation.gravitee.io/apim
  baseurl_source: declared
  description: The application API from Gravitee — 22 operation(s) for application.
  name: Gravitee Application API
  phrasing_intents:
  - id: listApplications
    intent: List applications registered in a security domain
    question: Which OAuth applications are registered in my security domain?
  - id: createApplication
    intent: Create an application in a security domain
    question: How do I register a new OAuth application in a security domain?
  - id: findApplication
    intent: Get an application in a security domain
    question: What are the details of one application in a security domain?
  - id: updateApplication
    intent: Replace an application's settings
    question: Can I overwrite an application's full configuration in one call?
  - id: deleteApplication
    intent: Delete an application from a security domain
    question: How do I remove an application from a security domain?
  - id: patchApplication
    intent: Patch an application's settings
    question: Can I change just one field of an application without resending everything?
  - id: getApplicationAnalytics
    intent: Get analytics for an application
    question: How many logins has an application had?
  - id: listAppFlows
    intent: List flows registered for an application
    question: What flows are registered for an application?
  phrasing_ops: 26
  slug: gravitee-application-api
- baseURL: https://documentation.gravitee.io/apim
  baseurl_source: declared
  description: The Authentication Device Notifier API from Gravitee — 5 operation(s) for authentication device notifier.
  name: Gravitee Authentication Device Notifier API
  phrasing_intents:
  - id: listAuthenticationDeviceNotifiers
    intent: List authentication device notifiers
    question: Which authentication device notifiers are registered for a security domain?
  - id: createAuthenticationDeviceNotifier
    intent: Create an authentication device notifier
    question: How do I register a new device notifier for push or SMS?
  - id: getAuthenticationDeviceNotifier
    intent: Get an authentication device notifier
    question: What type and configuration does a specific device notifier have?
  - id: updateAuthenticationDeviceNotifier
    intent: Update an authentication device notifier
    question: How do I change the configuration of an existing device notifier?
  - id: deleteAuthenticationDeviceNotifier
    intent: Delete an authentication device notifier
    question: How do I remove a device notifier I no longer use?
  phrasing_ops: 5
  slug: gravitee-authentication-device-notifier-api
- baseURL: https://documentation.gravitee.io/apim
  baseurl_source: declared
  description: The Authorization Engine API from Gravitee — 5 operation(s) for authorization engine.
  name: Gravitee Authorization Engine API
  phrasing_intents:
  - id: listAuthorizationEngines
    intent: List authorization engines in a domain
    question: Which authorization engines are registered in my security domain?
  - id: createAuthorizationEngine
    intent: Create an authorization engine
    question: How do I register a new authorization engine in a domain?
  - id: findAuthorizationEngine
    intent: Get an authorization engine
    question: What type and configuration does a specific authorization engine have?
  - id: updateAuthorizationEngine
    intent: Update an authorization engine
    question: Can I rename an authorization engine in a domain?
  - id: deleteAuthorizationEngine
    intent: Delete an authorization engine
    question: How do I remove an authorization engine from a domain?
  phrasing_ops: 5
  slug: gravitee-authorization-engine-api
- baseURL: https://documentation.gravitee.io/apim
  baseurl_source: declared
  description: The Bot Detection API from Gravitee — 5 operation(s) for bot detection.
  name: Gravitee Bot Detection API
  phrasing_intents:
  - id: listBotDetections
    intent: List bot detections on a domain
    question: Which bot detections are registered on my security domain?
  - id: createBotDetection
    intent: Create a bot detection
    question: How do I add a new bot detection rule to a domain?
  - id: getBotDetection
    intent: Get a bot detection
    question: What configuration does one bot detection have?
  - id: updateBotDetection
    intent: Update a bot detection
    question: How do I change the configuration of an existing bot detection?
  - id: deleteBotDetection
    intent: Delete a bot detection
    question: How do I remove a bot detection from a domain?
  phrasing_ops: 5
  slug: gravitee-bot-detection-api
- baseURL: https://documentation.gravitee.io/apim
  baseurl_source: declared
  description: The Certificate API from Gravitee — 8 operation(s) for certificate.
  name: Gravitee Certificate API
  phrasing_intents:
  - id: listCertificates
    intent: List certificates registered on a domain
    question: Which certificates are registered on my security domain?
  - id: createCertificate
    intent: Register a new certificate on a domain
    question: How do I register a new certificate for a security domain?
  - id: rotateCertificate
    intent: Generate a new system certificate
    question: How do I rotate the system certificate on a domain?
  - id: findCertificate
    intent: Get a certificate
    question: What type and configuration does a specific certificate have?
  - id: updateCertificate
    intent: Update a certificate
    question: How do I change the configuration of an existing certificate?
  - id: deleteCertificate
    intent: Delete a certificate
    question: How do I remove a certificate from a domain?
  - id: getCertificatePublicKey
    intent: Get a certificate's public key
    question: Where do I get the public key of a certificate?
  - id: getCertificatePublicKeys
    intent: Get all public keys of a certificate
    question: How do I get every public key a certificate has?
  phrasing_ops: 8
  slug: gravitee-certificate-api
- baseURL: https://documentation.gravitee.io/apim
  baseurl_source: declared
  description: The data-sources API from Gravitee — 1 operation(s) for data-sources.
  name: Gravitee Data Sources API
  phrasing_intents:
  - id: listAllDataSources
    intent: List identity provider data sources
    question: Which data sources can I use for identity provider creation?
  phrasing_ops: 1
  slug: gravitee-data-sources-api
- baseURL: https://documentation.gravitee.io/apim
  baseurl_source: declared
  description: The dataPlane API from Gravitee — 1 operation(s) for dataplane.
  name: Gravitee Data Plane API
  phrasing_intents:
  - id: listDataPlanes
    intent: List data planes in an environment
    question: Which data planes are available in my environment?
  phrasing_ops: 1
  slug: gravitee-dataplane-api
- baseURL: https://documentation.gravitee.io/apim
  baseurl_source: declared
  description: The device identifiers API from Gravitee — 2 operation(s) for device identifiers.
  name: Gravitee device identifiers API
  phrasing_intents:
  - id: listDeviceIdentifiers
    intent: List device identifiers in a security domain
    question: Which device identifiers are registered in my security domain?
  - id: createDeviceIdentifier
    intent: Create a device identifier
    question: How do I register a new device identifier in a security domain?
  - id: getDeviceIdentifier
    intent: Get a device identifier
    question: What configuration does a specific device identifier have?
  - id: updateDeviceIdentifier
    intent: Update a device identifier
    question: How do I change the configuration of an existing device identifier?
  - id: deleteDeviceIdentifier
    intent: Delete a device identifier
    question: How do I remove a device identifier from a security domain?
  phrasing_ops: 5
  slug: gravitee-device-identifiers-api
- baseURL: https://documentation.gravitee.io/apim
  baseurl_source: declared
  description: The devices API from Gravitee — 2 operation(s) for devices.
  name: Gravitee Devices API
  phrasing_intents:
  - id: listUserDevices
    intent: List devices registered by a user
    question: Which devices has a user registered in a security domain?
  - id: deleteUserDevice
    intent: Remove a registered device
    question: How do I revoke a device a user registered?
  phrasing_ops: 2
  slug: gravitee-devices-api
- baseURL: https://documentation.gravitee.io/apim
  baseurl_source: declared
  description: The dictionary API from Gravitee — 3 operation(s) for dictionary.
  name: Gravitee Dictionary API
  phrasing_intents:
  - id: listI18nDictionaries
    intent: List supported i18n dictionaries for a domain
    question: Which languages are supported for i18n dictionaries on my security domain?
  - id: createI18nDictionary
    intent: Add a new i18n dictionary for a language
    question: How do I add a new language dictionary to a security domain?
  - id: getI18nDictionary
    intent: Get an i18n dictionary
    question: What entries does a specific i18n dictionary contain?
  - id: putI18nDictionary
    intent: Update an i18n dictionary's description
    question: Can I change the description of an existing i18n dictionary?
  - id: deleteI18nDictionary
    intent: Delete an i18n dictionary
    question: How do I remove a language dictionary from a security domain?
  - id: replaceI18nDictionaryEntries
    intent: Replace all entries of an i18n dictionary
    question: Can I overwrite every entry of a language dictionary at once?
  phrasing_ops: 6
  slug: gravitee-dictionary-api
- baseURL: https://documentation.gravitee.io/apim
  baseurl_source: declared
  description: The domain API from Gravitee — 120 operation(s) for domain.
  name: Gravitee Domain API
  phrasing_intents:
  - id: listDomains
    intent: List security domains in an environment
    question: Which security domains are available to me in an environment?
  - id: createDomain
    intent: Create a security domain
    question: How do I create a new security domain in an environment?
  - id: findDomainByHrid
    intent: Get a security domain by human-readable ID
    question: Can I look up a security domain using its human-readable ID?
  - id: findDomain
    intent: Get a security domain
    question: How do I read the security domain settings?
  - id: updateDomain
    intent: Replace a security domain's settings
    question: How do I overwrite all settings of a security domain at once?
  - id: deleteDomain
    intent: Delete a security domain
    question: How do I delete a security domain?
  - id: patchDomain
    intent: Partially update a security domain
    question: How do I change just the password settings of a security domain?
  - id: findDomainAnalytics
    intent: Get analytics for a security domain
    question: How many logins did a security domain get over a date range?
  phrasing_ops: 14
  slug: gravitee-domain-api
- baseURL: https://documentation.gravitee.io/apim
  baseurl_source: declared
  description: The email API from Gravitee — 4 operation(s) for email.
  name: Gravitee Email API
  slug: gravitee-email-api
- baseURL: https://documentation.gravitee.io/apim
  baseurl_source: declared
  description: The Extension Grant API from Gravitee — 5 operation(s) for extension grant.
  name: Gravitee Extension Grant API
  phrasing_intents:
  - id: listExtensionGrants
    intent: List extension grants on a domain
    question: Which extension grants are registered on my security domain?
  - id: createExtensionGrant
    intent: Create an extension grant
    question: How do I register a new extension grant on a domain?
  - id: getExtensionGrant
    intent: Get an extension grant
    question: What type and configuration does a specific extension grant have?
  - id: updateExtensionGrant
    intent: Update an extension grant
    question: How do I change the configuration of an existing extension grant?
  - id: deleteExtensionGrant
    intent: Delete an extension grant
    question: How do I remove an extension grant from a domain?
  phrasing_ops: 5
  slug: gravitee-extension-grant-api
- baseURL: https://documentation.gravitee.io/apim
  baseurl_source: declared
  description: The Factor API from Gravitee — 5 operation(s) for factor.
  name: Gravitee Factor API
  phrasing_intents:
  - id: listFactors
    intent: List security factors in a domain
    question: Which authentication factors are registered in my security domain?
  - id: createFactor
    intent: Create a security factor
    question: How do I add a new factor type to a domain?
  - id: getFactor
    intent: Get a security factor
    question: What type and configuration does a specific factor have?
  - id: updateFactor
    intent: Update a security factor
    question: How do I change a factor's configuration?
  - id: deleteFactor
    intent: Delete a security factor
    question: How do I remove a factor from a domain?
  phrasing_ops: 5
  slug: gravitee-factor-api
- baseURL: https://documentation.gravitee.io/apim
  baseurl_source: declared
  description: The flow API from Gravitee — 2 operation(s) for flow.
  name: Gravitee Flow API
  phrasing_intents:
  - id: listDomainFlows
    intent: List the flows in a security domain
    question: Which flows are registered in my security domain?
  - id: defineDomainFlows
    intent: Create or replace a domain's flow list
    question: How do I set the complete list of flows for a domain?
  - id: getDomainFlow
    intent: Get a flow in a domain
    question: How do I look up one flow inside a domain?
  - id: updateDomainFlow
    intent: Update a flow in a security domain
    question: How do I change the pre or post conditions of a flow?
  phrasing_ops: 4
  slug: gravitee-flow-api
- baseURL: https://documentation.gravitee.io/apim
  baseurl_source: declared
  description: The form API from Gravitee — 7 operation(s) for form.
  name: Gravitee Form API
  phrasing_intents:
  - id: findApplicationForm
    intent: Get an application's form
    question: What form is configured for a specific application?
  - id: createApplicationForm
    intent: Create a form for an application
    question: How do I add a form to an application?
  - id: updateApplicationForm
    intent: Update an application's form
    question: Can I change the content of an existing application form?
  - id: deleteApplicationForm
    intent: Delete an application's form
    question: Can I remove a form from an application?
  - id: findForm
    intent: Get a domain form
    question: What form is available at the domain level?
  - id: createForm
    intent: Create a form at the domain level
    question: How do I create a form that applies across a domain?
  - id: renderDomainTemplate
    intent: Preview a form template rendered for a domain
    question: How do I preview a custom form template before saving it to a domain?
  - id: updateDomainForm
    intent: Update a domain form
    question: Can I edit a form that applies across a domain?
  phrasing_ops: 13
  slug: gravitee-form-api
- baseURL: https://documentation.gravitee.io/apim
  baseurl_source: declared
  description: The group API from Gravitee — 10 operation(s) for group.
  name: Gravitee Group API
  phrasing_intents:
  - id: listDomainGroups
    intent: List groups in a security domain
    question: Which groups exist in a security domain?
  - id: createGroup
    intent: Create a group in a security domain
    question: How do I create a group inside a security domain?
  - id: findGroup
    intent: Get a group in a security domain
    question: What are the details of one group in a domain?
  - id: updateGroup
    intent: Update a group in a security domain
    question: How do I rename a group in a security domain?
  - id: deleteGroup
    intent: Delete a group from a security domain
    question: How do I delete a group from a security domain?
  - id: getGroupMembers
    intent: List members of a domain group
    question: Who belongs to a group in a security domain?
  - id: addGroupMember
    intent: Add a member to a domain group
    question: How do I add a user to a group in a security domain?
  - id: removeGroupMember
    intent: Remove a member from a domain group
    question: How do I take a user out of a group in a security domain?
  phrasing_ops: 19
  slug: gravitee-group-api
- baseURL: https://documentation.gravitee.io/apim
  baseurl_source: declared
  description: The Identity Provider API from Gravitee — 8 operation(s) for identity provider.
  name: Gravitee Identity Provider API
  phrasing_intents:
  - id: listIdentityProviders
    intent: List identity providers in a domain
    question: Which identity providers are registered in a security domain?
  - id: createIdentityProvider
    intent: Create an identity provider in a domain
    question: How do I add a new identity provider to a security domain?
  - id: findIdentityProvider
    intent: Get an identity provider in a domain
    question: What type and configuration does a domain identity provider have?
  - id: updateIdentityProvider
    intent: Update an identity provider in a domain
    question: How do I change the configuration of an identity provider in a domain?
  - id: deleteIdentityProvider
    intent: Delete an identity provider from a domain
    question: How do I remove an identity provider from a security domain?
  - id: assignPasswordPolicyToIdp
    intent: Assign a password policy to a domain identity provider
    question: How do I enforce a password policy on a domain identity provider?
  - id: listIdentityProviders_1
    intent: List an organization's identity providers
    question: Which identity providers exist at the organization level?
  - id: createIdentityProvider_1
    intent: Create an organization-level identity provider
    question: How do I create an identity provider at the organization level?
  phrasing_ops: 11
  slug: gravitee-identity-provider-api
- baseURL: https://documentation.gravitee.io/apim
  baseurl_source: declared
  description: Manage organizations, environments, and platform installation
  name: Gravitee Installation API
  phrasing_intents:
  - id: listEnvironments
    intent: List the API Management environments
    question: Which environments exist in my Gravitee organization?
  - id: getEnvironment
    intent: Get an API Management environment
    question: What are the details of one environment?
  - id: getOrganization
    intent: Get the organization
    question: What are the details of my organization?
  - id: getOrganizationLicense
    intent: Get the organization license
    question: What license is my organization on?
  phrasing_ops: 4
  slug: gravitee-installation-api
- baseURL: https://documentation.gravitee.io/apim
  baseurl_source: declared
  description: Search request and error logs
  name: Gravitee Logs API
  phrasing_intents:
  - id: searchLogs
    intent: Search request logs in an environment
    question: How do I find the request logs for a specific environment?
  - id: listErrorKeys
    intent: List error keys for logs
    question: Which error keys have been logged in an environment?
  phrasing_ops: 2
  slug: gravitee-logs-api
- baseURL: https://documentation.gravitee.io/apim
  baseurl_source: declared
  description: The Password Policy API from Gravitee — 5 operation(s) for password policy.
  name: Gravitee Password Policy API
  phrasing_intents:
  - id: listPasswordPolicies
    intent: List password policies for a domain
    question: Which password policies are defined for my security domain?
  - id: createPasswordPolicy
    intent: Create a password policy
    question: How do I require passwords to include numbers and special characters?
  - id: getEffectivePasswordPolicy
    intent: Get the active password policy
    question: What password policy is actually enforced on a user?
  - id: getPasswordPolicy
    intent: Read a password policy
    question: What settings does a specific password policy have?
  - id: updatePasswordPolicy
    intent: Update a password policy
    question: How do I change the minimum length of a password policy?
  - id: deletePasswordPolicy
    intent: Delete a password policy
    question: How do I remove a password policy I no longer use?
  - id: setDefaultPolicy
    intent: Set a password policy as default
    question: How do I make a password policy the default for my domain?
  - id: evaluatePolicy
    intent: Evaluate a password against a policy
    question: Can I check whether a password meets a policy before saving it?
  phrasing_ops: 8
  slug: gravitee-password-policy-api
- baseURL: https://documentation.gravitee.io/apim
  baseurl_source: declared
  description: The platform API from Gravitee — 45 operation(s) for platform.
  name: Gravitee Platform API
  phrasing_intents:
  - id: listAuditEventTypes
    intent: List audit event types
    question: What audit event types are available for tracking?
  - id: getAlertServiceStatus
    intent: Check the alert service status
    question: Is the alert service up and running?
  - id: getPolicyStudioFlowSchema
    intent: Get the Policy Studio flow schema
    question: What does the Policy Studio flow schema look like?
  - id: getSpelGrammar
    intent: Get the SPEL grammar
    question: What SPEL grammar does the platform use?
  - id: getUserEmailRequired
    intent: Check whether users must have an email
    question: Must users provide an email address when registering?
  - id: getInstallation
    intent: Get platform installation information
    question: What installation information is available for this platform node?
  - id: getLicense
    intent: Get the current node license
    question: What license is installed on this platform node?
  - id: getSystemRole
    intent: Get a system role
    question: What permissions does a given system role grant?
  phrasing_ops: 8
  slug: gravitee-platform-api
- baseURL: https://documentation.gravitee.io/apim
  baseurl_source: declared
  description: The Plugin API from Gravitee — 37 operation(s) for plugin.
  name: Gravitee Plugin API
  phrasing_intents:
  - id: listAuthenticationDeviceNotifierPlugins
    intent: List authentication device notifier plugins
    question: Which plugins are available for sending authentication device notifications?
  - id: getAuthenticationDeviceNotifierPlugin
    intent: Get an authentication device notifier plugin
    question: How do I look up one device notifier plugin by ID?
  - id: getAuthenticationDeviceNotifierPluginSchema
    intent: Get a device notifier plugin's configuration schema
    question: What configuration fields does a device notifier plugin expect?
  - id: listAuthorizationEnginePlugins
    intent: List authorization engine plugins
    question: Which authorization engines can I use for policy evaluation?
  - id: getAuthorizationEnginePlugin
    intent: Get an authorization engine plugin
    question: How do I fetch one authorization engine plugin by ID?
  - id: getAuthorizationEnginePluginSchema
    intent: Get an authorization engine plugin's configuration schema
    question: What configuration does an authorization engine plugin require?
  - id: listBotDetectionsPlugins
    intent: List bot detection plugins
    question: Which bot detection plugins are available for protecting my APIs?
  - id: getBotDetectionPlugin
    intent: Get a bot detection plugin
    question: How do I look up one bot detection plugin by ID?
  phrasing_ops: 37
  slug: gravitee-plugin-api
- baseURL: https://documentation.gravitee.io/apim
  baseurl_source: declared
  description: The protected-resource API from Gravitee — 8 operation(s) for protected-resource.
  name: Gravitee Protected Resource API
  phrasing_intents:
  - id: listProtectedResources
    intent: List protected resources in a domain
    question: Which protected resources are registered in my security domain?
  - id: createProtectedResource
    intent: Register a protected resource
    question: How do I register a new protected resource for OAuth clients?
  - id: findProtectedResource
    intent: Get a protected resource
    question: What resource identifiers and settings does a protected resource have?
  - id: updateProtectedResource
    intent: Replace a protected resource's settings
    question: How do I overwrite a protected resource's settings entirely?
  - id: deleteProtectedResource
    intent: Delete a protected resource
    question: How do I remove a protected resource from a domain?
  - id: patchProtectedResource
    intent: Patch a protected resource's settings
    question: Can I rotate a protected resource's certificate without replacing its settings?
  - id: getMembers_1
    intent: List members of a protected resource
    question: Who has access to a protected resource?
  - id: addOrUpdateMember_2
    intent: Add or update a protected resource member
    question: How do I grant a user or client access to a protected resource?
  phrasing_ops: 14
  slug: gravitee-protected-resource-api
- baseURL: https://documentation.gravitee.io/apim
  baseurl_source: declared
  description: The Reporter API from Gravitee — 7 operation(s) for reporter.
  name: Gravitee Reporter API
  phrasing_intents:
  - id: listDomainReporters
    intent: List a domain's security reporters
    question: Which reporters are registered on a security domain?
  - id: createDomainReporter
    intent: Create a reporter on a security domain
    question: How do I register a new reporter on a security domain?
  - id: getDomainReporter
    intent: Get a security domain reporter
    question: What type and configuration does a domain reporter have?
  - id: updateDomainReporter
    intent: Update a security domain reporter
    question: How do I change the configuration of a domain reporter?
  - id: deleteDomainReporter
    intent: Delete a security domain reporter
    question: How do I remove a reporter from a security domain?
  - id: getOrgReporters
    intent: List reporters in an organization
    question: Which report destinations are configured in my organization?
  - id: createOrgReporter
    intent: Create a reporter for an organization
    question: How do I add a reporter to my organization?
  - id: getOrgReporter
    intent: Get an organization-level reporter
    question: What type and configuration does an organization reporter have?
  phrasing_ops: 10
  slug: gravitee-reporter-api
- baseURL: https://documentation.gravitee.io/apim
  baseurl_source: declared
  description: The Resource API from Gravitee — 5 operation(s) for resource.
  name: Gravitee Resource API
  phrasing_intents:
  - id: listResources
    intent: List resources in a security domain
    question: Which resources are registered in my security domain?
  - id: createResource
    intent: Create a resource in a security domain
    question: How do I register a new resource in a security domain?
  - id: getResource
    intent: Get a resource in a security domain
    question: What configuration does a particular resource in my domain have?
  - id: updateResource
    intent: Update a resource in a security domain
    question: Can I change the configuration of an existing resource?
  - id: deleteResource
    intent: Delete a resource from a security domain
    question: How do I remove a resource from a security domain?
  phrasing_ops: 5
  slug: gravitee-resource-api
- baseURL: https://documentation.gravitee.io/apim
  baseurl_source: declared
  description: The role API from Gravitee — 4 operation(s) for role.
  name: Gravitee Role API
  phrasing_intents:
  - id: findRoles
    intent: List roles in a security domain
    question: Which roles are defined in a domain?
  - id: createRole
    intent: Create a role on a domain
    question: How do I create a new role for API access on a domain?
  - id: findRole
    intent: Get a role in a security domain
    question: What permissions does a specific domain role have?
  - id: updateRole
    intent: Update a role in a security domain
    question: How do I change the permissions on a domain role?
  - id: deleteRole
    intent: Delete a role in a security domain
    question: How do I remove a role from a domain?
  - id: listRoles
    intent: List roles in an organization
    question: What roles exist at the organization level?
  - id: createRole_1
    intent: Create an organization-level role
    question: How do I create a role that applies across the whole organization?
  - id: getRole
    intent: Get an organization-level role
    question: What permissions does a platform role have?
  phrasing_ops: 10
  slug: gravitee-role-api
- baseURL: https://documentation.gravitee.io/apim
  baseurl_source: declared
  description: The scope API from Gravitee — 2 operation(s) for scope.
  name: Gravitee Scope API
  phrasing_intents:
  - id: listScopes
    intent: List OAuth scopes in a security domain
    question: What OAuth scopes are defined in my security domain?
  - id: createScope
    intent: Create an OAuth scope
    question: How do I add a new OAuth scope to a security domain?
  - id: findScope
    intent: Get one OAuth scope
    question: What are the details of a single scope in my domain?
  - id: updateScope
    intent: Replace an OAuth scope
    question: How do I overwrite an existing scope's name and description?
  - id: deleteScope
    intent: Delete an OAuth scope
    question: How do I remove a scope from a security domain?
  - id: patchScope
    intent: Update a scope
    question: Can I change the discovery or expiry of an API scope?
  phrasing_ops: 6
  slug: gravitee-scope-api
- baseURL: https://documentation.gravitee.io/apim
  baseurl_source: declared
  description: Manage subscriptions between applications and plans
  name: Gravitee Subscriptions API
  phrasing_intents:
  - id: listApiSubscriptions
    intent: List subscriptions to an API
    question: Which applications have subscribed to a particular API?
  - id: listSubscriptions
    intent: List all subscriptions in an environment
    question: What subscriptions exist across all APIs in an environment?
  - id: createSubscription
    intent: Subscribe an application to an API plan
    question: How do I subscribe an application to an API plan?
  - id: getSubscription
    intent: Get a subscription
    question: What are the details of one subscription?
  - id: acceptSubscription
    intent: Accept a subscription
    question: How do I approve a pending application subscription?
  - id: rejectSubscription
    intent: Reject a subscription
    question: How do I decline an application's subscription request?
  phrasing_ops: 6
  slug: gravitee-subscriptions-api
- baseURL: https://documentation.gravitee.io/apim
  baseurl_source: declared
  description: The theme API from Gravitee — 2 operation(s) for theme.
  name: Gravitee Theme API
  phrasing_intents:
  - id: listThemes
    intent: List themes on a security domain
    question: Which login themes are configured on my security domain?
  - id: createTheme
    intent: Create a theme on a security domain
    question: How do I upload a custom CSS theme to a security domain?
  - id: getTheme
    intent: Get a theme on a security domain
    question: What colors and logo does a particular domain theme use?
  - id: updateTheme
    intent: Update a theme on a security domain
    question: How do I change the logo or colors of an existing domain theme?
  - id: deleteTheme
    intent: Delete a theme on a security domain
    question: How do I remove a theme from a security domain?
  phrasing_ops: 5
  slug: gravitee-theme-api
- baseURL: https://documentation.gravitee.io/apim
  baseurl_source: declared
  description: Customize developer portal and console themes
  name: Gravitee UI API
  phrasing_intents:
  - id: listUiThemes
    intent: List UI themes
    question: Which custom themes are available for the portal?
  - id: createUiTheme
    intent: Create a UI theme
    question: How do I add a custom theme to the portal?
  - id: getCurrentUiTheme
    intent: Get the current UI theme
    question: Which theme is currently applied to the portal?
  - id: getUiCustomization
    intent: Get portal UI customization
    question: How do I read the portal's current UI customization?
  phrasing_ops: 4
  slug: gravitee-ui-api
- baseURL: https://documentation.gravitee.io/apim
  baseurl_source: declared
  description: The user API from Gravitee — 38 operation(s) for user.
  name: Gravitee User API
  phrasing_intents:
  - id: listUsers
    intent: List users in a security domain
    question: Who are the users in my security domain?
  - id: createUser
    intent: Create a user in a security domain
    question: How do I add a new user to a security domain?
  - id: bulkUserOperation
    intent: Create, update or delete many users at once
    question: Can I import a batch of users into a security domain?
  - id: findUser
    intent: Get a user in a security domain
    question: What details are stored for one user in a security domain?
  - id: updateUser
    intent: Update a user in a security domain
    question: How do I change a user's email or name in a security domain?
  - id: deleteUser
    intent: Delete a user from a security domain
    question: How do I remove a user from a security domain?
  - id: listUserAuditLogs
    intent: List a user's audit log
    question: Who changed a user's account and when?
  - id: getUserAuditLog
    intent: Get one user audit log entry
    question: What happened in a single audit log entry for a user?
  phrasing_ops: 45
  slug: gravitee-user-api
- baseURL: https://cockpit.gravitee.io
  baseurl_source: declared
  description: The API Alerts API from Gravitee — 5 operation(s) for api alerts.
  name: Gravitee API Alerts API
  phrasing_intents:
  - id: getApiAlerts
    intent: List an API's alert conditions
    question: What conditions are set on an API's alerts?
  - id: createApiAlert
    intent: Create an alert on an API
    question: How do I get an alert sent when an API's response time crosses a threshold?
  - id: getPlatformAlertsAnalytics
    intent: Get analytics for an API's alerts
    question: How many events has an API's alert fired over a time range?
  - id: getApiAlertsStatus
    intent: Get the alerting status of an API
    question: Is alerting currently on for an API?
  - id: updateApiAlert
    intent: Update an API alert's severity
    question: How do I change the severity of an existing API alert?
  - id: deleteApiAlert
    intent: Delete an API alert
    question: How do I remove an alert from an API?
  - id: getApiAlertEvents
    intent: List events for an API alert
    question: What events triggered a particular API alert?
  phrasing_ops: 7
  slug: gravitee-api-alerts-api
- baseURL: https://cockpit.gravitee.io
  baseurl_source: declared
  description: The API Analytics API from Gravitee — 1 operation(s) for api analytics.
  name: Gravitee API Analytics API
  phrasing_intents:
  - id: getApiAnalyticsHits
    intent: Get API hit analytics
    question: How many hits did my API get over a time range?
  phrasing_ops: 1
  slug: gravitee-api-analytics-api
- baseURL: https://cockpit.gravitee.io
  baseurl_source: declared
  description: The API Audits API from Gravitee — 2 operation(s) for api audits.
  name: Gravitee API Audits API
  phrasing_intents:
  - id: getApiAudits
    intent: List audit logs for an API
    question: Who changed my API in the last week?
  - id: getApiAuditEvents
    intent: List audit event types for an API
    question: Which audit event types can I filter an API's audit trail by?
  phrasing_ops: 2
  slug: gravitee-api-audits-api
- baseURL: https://cockpit.gravitee.io
  baseurl_source: declared
  description: The API Definition API from Gravitee — 1 operation(s) for api definition.
  name: Gravitee API Definition API
  phrasing_intents:
  - id: getApiDefinition
    intent: Export an API definition as JSON
    question: How do I download the full definition of an API in JSON?
  - id: patch
    intent: Apply JSON patches to an API definition
    question: How do I change an API's definition with JSON patches?
  phrasing_ops: 2
  slug: gravitee-api-definition-api
- baseURL: https://cockpit.gravitee.io
  baseurl_source: declared
  description: The API Events API from Gravitee — 6 operation(s) for api events.
  name: Gravitee API Events API
  phrasing_intents:
  - id: getApiEventsEvents
    intent: List an API's lifecycle events (v3)
    question: What lifecycle events happened on an API in the v3 API?
  - id: searchApiEvents
    intent: Search an API's events (v3)
    question: Can I search an API's events by date range in the v3 API?
  - id: getEvent
    intent: Get an API event (v3)
    question: What happened in a single lifecycle event on an API in the v3 API?
  - id: getApiEventsEvents_1
    intent: List an API's events (v4)
    question: What events happened on an API in the v4 API?
  - id: searchApiEvents_1
    intent: List events for an API
    question: What events have been recorded against an API?
  - id: getEvent_1
    intent: Get an API event (v4)
    question: What happened in a single event on an API in the v4 API?
  phrasing_ops: 6
  slug: gravitee-api-events-api
- baseURL: https://cockpit.gravitee.io
  baseurl_source: declared
  description: The API Health API from Gravitee — 4 operation(s) for api health.
  name: Gravitee API Health API
  phrasing_intents:
  - id: getApiHealth
    intent: Get health-check statistics for an API
    question: How healthy is my API's health check right now?
  - id: getApiHealthAverage
    intent: Get average health-check statistics for an API
    question: What is the average health of my API over a time range?
  - id: getApiHealthCheckLogs
    intent: List health-check logs for an API
    question: Where can I see the history of my API's health checks?
  - id: getApiHealthCheckLog
    intent: Get one health-check log entry
    question: What happened in a specific health-check log entry?
  phrasing_ops: 4
  slug: gravitee-api-health-api
- baseURL: https://cockpit.gravitee.io
  baseurl_source: declared
  description: The API Keys API from Gravitee — 14 operation(s) for api keys.
  name: Gravitee API Keys API
  phrasing_intents:
  - id: getApiKeysForApiSubscription
    intent: List the API keys of an API subscription
    question: What API keys have been issued to one of my API subscriptions?
  - id: renewSubscriptionApiKeysForApiSubscription
    intent: Renew the API key of an API subscription
    question: How do I issue a replacement key for an API subscription I manage?
  - id: updateApiKeyForApiSubscription
    intent: Update an API key on an API subscription
    question: Can I pause or change the expiry of a key issued to an API subscription?
  - id: revokeApiKeyForApiSubscription
    intent: Revoke an API key on an API subscription
    question: How do I permanently disable a leaked key on an API subscription?
  - id: reactivateApiKeyForApiSubscription
    intent: Reactivate a revoked key on an API subscription
    question: How do I bring a revoked key back into use on an API subscription?
  - id: getApiKeysForApplication
    intent: List all API keys of an application
    question: What API keys has my application received across all its subscriptions?
  - id: renewApiKeyForApplicationSubscription
    intent: Renew the API key of an application
    question: How do I renew an application's API key without naming a specific subscription?
  - id: revokeApiKeyForApplication
    intent: Revoke an API key held by an application
    question: How do I disable a specific key belonging to an application?
  phrasing_ops: 16
  slug: gravitee-api-keys-api
- baseURL: https://cockpit.gravitee.io
  baseurl_source: declared
  description: The API Logs API from Gravitee — 3 operation(s) for api logs.
  name: Gravitee API Logs API
  phrasing_intents:
  - id: getApiLogs
    intent: Search an API's logs
    question: How do I find the requests an API received between two timestamps?
  - id: exportApiLogsAsCSV
    intent: Export an API's logs to CSV
    question: Can I download an API's logs as a CSV file?
  - id: getApiLog
    intent: Get one API log entry
    question: How do I read a single request log entry for an API?
  phrasing_ops: 3
  slug: gravitee-api-logs-api
- baseURL: https://cockpit.gravitee.io
  baseurl_source: declared
  description: The API Media API from Gravitee — 4 operation(s) for api media.
  name: Gravitee API Media API
  phrasing_intents:
  - id: uploadApiMediaImage
    intent: Upload an image for an API
    question: How do I upload a logo or banner image for an API?
  - id: getApiMediaImage
    intent: Get an API media image
    question: How do I download a logo or banner I uploaded for an API?
  - id: deleteApiMedia
    intent: Delete an API media image
    question: How do I remove a logo or banner from an API?
  - id: getApiPageMedia
    intent: List media on an API page (v3)
    question: What images are attached to an API page in the older v3 API?
  - id: attachApiPageMedia
    intent: Attach an image to an API page (v3)
    question: How do I add a logo to an API page in the older v3 API?
  - id: getApiPageMedia_1
    intent: List media on an API page (v4)
    question: Which images are on an API page in the v4 API?
  - id: attachApiPageMedia_1
    intent: Attach a file to an API page
    question: How do I add an image to an API document page?
  phrasing_ops: 7
  slug: gravitee-api-media-api
- baseURL: https://cockpit.gravitee.io
  baseurl_source: declared
  description: The API Memberships API from Gravitee — 6 operation(s) for api memberships.
  name: Gravitee API Memberships API
  phrasing_intents:
  - id: getApiMembers
    intent: List members of an API
    question: Who are the members of an API in my organization?
  - id: addOrUpdateApiMember
    intent: Add or update an API member
    question: How do I add a new member to an API?
  - id: deleteApiMember
    intent: Remove a member from an API
    question: How do I remove a user from an API?
  - id: getApiMembersPermissions
    intent: Get API member permissions
    question: What permissions do API members have?
  - id: transferApiMemberOwnership
    intent: Transfer API ownership
    question: How do I hand over ownership of an API to someone else?
  - id: getApiMembers_1
    intent: List members of an API (v4)
    question: Who are the members of an API in the v4 API?
  - id: addOrUpdateApiMember_1
    intent: Add or update a member on an API
    question: How do I give a user access to an API through a role?
  - id: deleteApiMember_1
    intent: Remove a member from an API (v4)
    question: How do I remove a user from an API with the v4 API?
  phrasing_ops: 10
  slug: gravitee-api-memberships-api
- baseURL: https://cockpit.gravitee.io
  baseurl_source: declared
  description: The API Metadata API from Gravitee — 4 operation(s) for api metadata.
  name: Gravitee API Metadata API
  phrasing_intents:
  - id: getApiMetadatas
    intent: List metadata on an API (v3)
    question: What custom metadata is attached to an API in the legacy v3 API?
  - id: createApiMetadata
    intent: Add metadata to an API (v3)
    question: How do I attach a custom metadata key to an API with the v3 API?
  - id: getApiMetadata
    intent: Get one API metadata value (v3)
    question: What value is stored in a specific metadata key on an API?
  - id: updateApiMetadata
    intent: Update an API metadata value (v3)
    question: How do I change the value of an existing metadata key on an API?
  - id: deleteApiMetadata
    intent: Delete an API metadata entry (v3)
    question: How do I remove a metadata key from an API?
  - id: getApiMetadatas_1
    intent: List an API's metadata fields
    question: What custom fields are set on an API in an environment?
  - id: createApiMetadata_1
    intent: Add a metadata field to an API
    question: How do I add a custom field to an API?
  - id: getApiMetadata_1
    intent: Get one metadata field on an API
    question: How do I read a single metadata field on an API?
  phrasing_ops: 10
  slug: gravitee-api-metadata-api
- baseURL: https://cockpit.gravitee.io
  baseurl_source: declared
  description: The API Notifications API from Gravitee — 2 operation(s) for api notifications.
  name: Gravitee API Notifications API
  phrasing_intents:
  - id: getApiNotificationSettings
    intent: Get an API's notification settings
    question: What notification settings are configured for an API?
  - id: updateApiPortalNotificationSettings
    intent: Update an API's portal notification settings
    question: How do I change the portal notification settings for an API?
  - id: createApiNotificationSettings
    intent: Create notification settings for an API
    question: How do I set up notifications for an API?
  - id: updateApiGeneralNotificationSettings
    intent: Update generic notification settings
    question: How do I edit a generic notification setting on an API?
  - id: deleteApiNotificationSettings
    intent: Delete notification settings from an API
    question: How do I remove notification settings from an API?
  phrasing_ops: 5
  slug: gravitee-api-notifications-api
- baseURL: https://cockpit.gravitee.io
  baseurl_source: declared
  description: The API Pages API from Gravitee — 12 operation(s) for api pages.
  name: Gravitee API Pages API
  phrasing_intents:
  - id: getApiPages
    intent: List an API's documentation pages
    question: How do I list all the documentation pages on an API?
  - id: createApiPage
    intent: Create a documentation page on an API
    question: How do I add a new page to an API's documentation?
  - id: fetchAllApiPages
    intent: Refresh all API pages by calling their fetchers
    question: How do I force all API documentation pages to reload their content?
  - id: updateApiPageImportFiles
    intent: Import pages into an API (legacy endpoint)
    question: Is there a legacy /apis call to import pages into an API's documentation pages?
  - id: importApiPageFiles
    intent: Import pages into an API (legacy endpoint)
    question: Can I POST a batch import of pages into an API's documentation pages with the older endpoint?
  - id: getApiPage
    intent: Get an API page (legacy endpoint)
    question: Can I fetch a single documentation page from an API with the older endpoint?
  - id: updateApiPage
    intent: Update an API page (legacy endpoint)
    question: Can I update one documentation page on an API with the older endpoint?
  - id: deleteApiPage
    intent: Delete an API page (legacy endpoint)
    question: Can I delete a documentation page from an API with the older endpoint?
  phrasing_ops: 24
  slug: gravitee-api-pages-api
- baseURL: https://cockpit.gravitee.io
  baseurl_source: declared
  description: The API Plans API from Gravitee — 6 operation(s) for api plans.
  name: Gravitee API Plans API
  phrasing_intents:
  - id: getApiPlans
    intent: List an API's plans
    question: What plans are available for an API in my environment?
  - id: createApiPlan
    intent: Create a plan for an API
    question: How do I create a new plan for an API with a security scheme and flows?
  - id: getApiPlan
    intent: Get an API plan
    question: What security scheme and status does a particular API plan have?
  - id: updateApiPlan
    intent: Update an API product plan
    question: Can I change the name or description of an API plan?
  - id: deleteApiPlan
    intent: Delete an API plan
    question: How do I remove a plan from an API?
  - id: closeApiPlan
    intent: Close an API plan
    question: How do I close an API plan so it can no longer be subscribed to?
  - id: deprecateApiPlan
    intent: Deprecate an API plan
    question: How do I deprecate an API plan so consumers are warned?
  - id: depreciateApiPlan
    intent: Deprecated endpoint for deprecating a plan
    question: Is there an older deprecated endpoint for deprecating an API plan?
  phrasing_ops: 9
  slug: gravitee-api-plans-api
- baseURL: https://cockpit.gravitee.io
  baseurl_source: declared
  description: The API Quality API from Gravitee — 2 operation(s) for api quality.
  name: Gravitee API Quality API
  phrasing_intents:
  - id: getApiQualityRules
    intent: List an API's quality rules
    question: Which quality rules are configured for an API?
  - id: createApiQualityRule
    intent: Add a quality rule to an API
    question: How do I add a new quality rule to an API?
  - id: updateApiQualityRule
    intent: Update an API's quality rule
    question: Can I change an existing quality rule on an API?
  phrasing_ops: 3
  slug: gravitee-api-quality-api
- baseURL: https://cockpit.gravitee.io
  baseurl_source: declared
  description: The API Ratings API from Gravitee — 12 operation(s) for api ratings.
  name: Gravitee API Ratings API
  phrasing_intents:
  - id: getApiRating
    intent: List ratings for an API (v3)
    question: What ratings have users given an API in the v3 API?
  - id: createApiRating
    intent: Rate an API (v3)
    question: How do I give an API a star rating with the v3 API?
  - id: getApiRatingByApiAndUser
    intent: Get my rating for an API (v3)
    question: What rating did I give an API on the v3 API?
  - id: getApiRatingSummaryByApi
    intent: Get an API's rating summary (v3)
    question: What is the average rating and count for an API on v3?
  - id: updateApiRating
    intent: Update an API rating (v3)
    question: How do I change a rating I already gave an API on v3?
  - id: deleteApiRating
    intent: Delete a rating from an API
    question: Can a user remove a rating they posted on an API?
  - id: createApiRatingAnswer
    intent: Answer a rating (v3)
    question: How do I reply to an API rating with the v3 API?
  - id: deleteApiRatingAnswer
    intent: Delete a rating answer (v3)
    question: How do I remove a comment I left on an API rating on v3?
  phrasing_ops: 16
  slug: gravitee-api-ratings-api
- baseURL: https://cockpit.gravitee.io
  baseurl_source: declared
  description: The API Subscriptions API from Gravitee — 16 operation(s) for api subscriptions.
  name: Gravitee API Subscriptions API
  phrasing_intents:
  - id: getApiSubscribers
    intent: List subscribers to an API
    question: Who has subscribed to my API?
  - id: getApiSubscriptions
    intent: List subscriptions to an API
    question: Which applications are subscribed to my API?
  - id: createSubscriptionToApi
    intent: Subscribe an application to an API plan
    question: How do I subscribe an application to an API plan?
  - id: verifyApiKeyCreation
    intent: Check if an API key can be created for a subscription
    question: Can a given API key already be used for a subscription?
  - id: exportApiSubscriptionsLogsAsCSV
    intent: Export API subscription logs as CSV
    question: Can I export API subscription logs to a CSV file?
  - id: getApiSubscription
    intent: Get an API subscription
    question: What are the details of one subscription to an API?
  - id: updateApiSubscription
    intent: Update an API subscription
    question: Can I change the configuration of an existing API subscription?
  - id: processApiSubscription
    intent: Accept or reject an API subscription
    question: How do I accept a pending API subscription?
  phrasing_ops: 20
  slug: gravitee-api-subscriptions-api
- baseURL: https://cockpit.gravitee.io
  baseurl_source: declared
  description: The Application Alerts API from Gravitee — 3 operation(s) for application alerts.
  name: Gravitee Application Alerts API
  phrasing_intents:
  - id: getApplicationAlerts
    intent: List an application's alert rules
    question: Which alert rules are configured on my application?
  - id: createApplicationAlert
    intent: Create an alert on an application
    question: How do I get an alert sent when my application's events cross a threshold?
  - id: getApplicationAlertsStatus
    intent: Get the alerting status of an application
    question: Is alerting currently active for my application?
  - id: updateApplicationAlert
    intent: Update an application alert
    question: How do I change the severity of an existing application alert?
  - id: deleteApplicationAlert
    intent: Delete an application alert
    question: How do I remove an alert rule from my application?
  phrasing_ops: 5
  slug: gravitee-application-alerts-api
- baseURL: https://cockpit.gravitee.io
  baseurl_source: declared
  description: The Application Analytics API from Gravitee — 1 operation(s) for application analytics.
  name: Gravitee Application Analytics API
  phrasing_intents:
  - id: getApplicationAnalyticsHits
    intent: Get application analytics
    question: How many hits has my application received over a time range?
  phrasing_ops: 1
  slug: gravitee-application-analytics-api
- baseURL: https://cockpit.gravitee.io
  baseurl_source: declared
  description: The Application Logs API from Gravitee — 3 operation(s) for application logs.
  name: Gravitee Application Logs API
  phrasing_intents:
  - id: getApplicationLogs
    intent: Search an application's logs
    question: How do I find the logs for one of my applications?
  - id: exportApplicationLogsAsCSV
    intent: Export an application's logs to CSV
    question: How do I download an application's logs as a CSV file?
  - id: getApplicationLog
    intent: Get one application log entry
    question: How do I read a single log entry from an application?
  phrasing_ops: 3
  slug: gravitee-application-logs-api
- baseURL: https://cockpit.gravitee.io
  baseurl_source: declared
  description: The Application Memberships API from Gravitee — 3 operation(s) for application memberships.
  name: Gravitee Application Memberships API
  phrasing_intents:
  - id: getApplicationMembers
    intent: List members of an application
    question: Who are the members of an application?
  - id: addOrUpdateApplicationMember
    intent: Add or update an application member
    question: How do I add a user to an application?
  - id: deleteApplicationMember
    intent: Remove an application member
    question: How do I remove a user from an application?
  - id: getApplicationMemberPermissions
    intent: List an application's member permissions
    question: What permissions do application members have?
  - id: transferApplicationOwnership
    intent: Transfer application ownership
    question: How do I hand over ownership of an application?
  phrasing_ops: 5
  slug: gravitee-application-memberships-api
- baseURL: https://cockpit.gravitee.io
  baseurl_source: declared
  description: The Application Metadata API from Gravitee — 2 operation(s) for application metadata.
  name: Gravitee Application Metadata API
  phrasing_intents:
  - id: getApplicationMetadatas
    intent: List an application's metadata
    question: What custom metadata is stored on an application?
  - id: createApplicationMetadata
    intent: Add custom metadata to an application
    question: How do I store a custom field on an application?
  - id: getApplicationMetadata
    intent: Get one application metadata field
    question: What value does one custom metadata field hold on an application?
  - id: updateApplicationMetadata
    intent: Update an application metadata field
    question: How do I change the value of an existing application metadata field?
  - id: deleteApplicationMetadata
    intent: Delete an application metadata field
    question: How do I remove a custom metadata field from an application?
  phrasing_ops: 5
  slug: gravitee-application-metadata-api
- baseURL: https://cockpit.gravitee.io
  baseurl_source: declared
  description: The Application Notifications API from Gravitee — 2 operation(s) for application notifications.
  name: Gravitee Application Notifications API
  phrasing_intents:
  - id: getApplicationNotificationSettings
    intent: Get an application's notification settings
    question: What notification settings are configured for my application?
  - id: updateApplicationPortalNotificationSettings
    intent: Update an application's portal notification settings
    question: How do I change the portal notification hooks for an application?
  - id: createApplicationNotificationSettings
    intent: Create notification settings for an application
    question: How do I set up notifications for an application?
  - id: updateApplicationGeneralNotificationSettings
    intent: Update generic notification settings
    question: Can I edit a specific notification setting on an application?
  - id: deleteApplicationNotificationSettings
    intent: Delete an application's notification settings
    question: How do I remove notification settings from an application?
  phrasing_ops: 5
  slug: gravitee-application-notifications-api
- baseURL: https://cockpit.gravitee.io
  baseurl_source: declared
  description: The Application Subscriptions API from Gravitee — 4 operation(s) for application subscriptions.
  name: Gravitee Application Subscriptions API
  phrasing_intents:
  - id: getApiSubscribed
    intent: List APIs a connected app subscribes to
    question: Which APIs has a connected application subscribed to in my environment?
  - id: getApplicationSubscriptions
    intent: List an application's API subscriptions
    question: What plans has a connected application subscribed to?
  - id: createSubscriptionWithApplication
    intent: Subscribe a connected app to a plan
    question: How do I connect a connected application to an API plan?
  - id: getApplicationSubscription
    intent: Get an application subscription
    question: What are the details of one application's subscription?
  - id: updateApplicationSubscription
    intent: Update an application subscription
    question: Can I change the filter on an existing app subscription?
  - id: closeApplicationSubscription
    intent: Close an application subscription
    question: How do I end a connected application's subscription?
  - id: changeSubscriptionConsumerStatus
    intent: Change an application subscription's status
    question: Can I suspend or reactivate an application's subscription?
  phrasing_ops: 7
  slug: gravitee-application-subscriptions-api
- baseURL: https://cockpit.gravitee.io
  baseurl_source: declared
  description: The Auth API from Gravitee — 1 operation(s) for auth.
  name: Gravitee Auth API
  phrasing_intents:
  - id: tokenExchange
    intent: Exchange a cockpit token
    question: How do I exchange a cockpit token for an API key?
  phrasing_ops: 1
  slug: gravitee-auth-api
- baseURL: https://cockpit.gravitee.io
  baseurl_source: declared
  description: The Authentication API from Gravitee — 4 operation(s) for authentication.
  name: Gravitee Authentication API
  phrasing_intents:
  - id: exchangeAuthorizationCode_1
    intent: Exchange an OAuth authorization code for a token (org)
    question: How do I trade an OAuth code for a token in an organization?
  - id: tokenExchange_2
    intent: Exchange a token for an identity (org)
    question: Can I exchange an access token for a different identity in an organization?
  - id: exchangeAuthorizationCode
    intent: Exchange an OAuth authorization code for a token (env)
    question: How do I exchange an OAuth code for a token in an environment?
  - id: tokenExchange_1
    intent: Exchange an OAuth token for a management token
    question: Can I exchange an OAuth2 token for an admin token?
  phrasing_ops: 4
  slug: gravitee-authentication-api
- baseURL: https://cockpit.gravitee.io
  baseurl_source: declared
  description: The Categories API from Gravitee — 4 operation(s) for categories.
  name: Gravitee Categories API
  phrasing_intents:
  - id: getCategories
    intent: List the API categories in an environment
    question: Which categories are defined for my API portal environment?
  - id: updateCategories
    intent: Replace the category list
    question: How do I overwrite the whole list of categories at once?
  - id: createCategory
    intent: Create a category
    question: How do I add a new category to my API portal?
  - id: getCategory
    intent: Get a category
    question: What name and order does a specific category have?
  - id: updateCategory
    intent: Update a category
    question: How do I rename an existing category?
  - id: deleteCategory
    intent: Delete a category
    question: How do I remove a category from my API portal?
  - id: getCategoryBackground
    intent: Get a category's background image
    question: Where do I download the background image for a category?
  - id: getCategoryPicture
    intent: Get a category's picture
    question: What is the logo picture of a category?
  phrasing_ops: 8
  slug: gravitee-categories-api
- baseURL: https://cockpit.gravitee.io
  baseurl_source: declared
  description: The Client Registration Providers API from Gravitee — 2 operation(s) for client registration providers.
  name: Gravitee Client Registration Providers API
  phrasing_intents:
  - id: getClientRegistrationProviders
    intent: List client registration providers
    question: Which client registration providers are configured in my environment?
  - id: createClientRegistrationProvider
    intent: Create a client registration provider
    question: How do I register an OAuth client registration provider with a discovery endpoint?
  - id: getClientRegistrationProvider
    intent: Get a client registration provider
    question: What scopes and renewal settings does a client registration provider have?
  - id: updateClientRegistrationProvider
    intent: Update a client registration provider
    question: How do I change the scopes or discovery endpoint of an existing registration provider?
  - id: deleteClientRegistrationProvider
    intent: Delete a client registration provider
    question: How do I remove a client registration provider from an environment?
  phrasing_ops: 5
  slug: gravitee-client-registration-providers-api
- baseURL: https://cockpit.gravitee.io
  baseurl_source: declared
  description: The Configuration API from Gravitee — 16 operation(s) for configuration.
  name: Gravitee Configuration API
  phrasing_intents:
  - id: getIdentityProviders
    intent: List identity providers in an organization
    question: Which identity providers are configured in my organization?
  - id: createIdentityProvider
    intent: Create an identity provider
    question: How do I add a new SSO identity provider to my organization?
  - id: getIdentityProvider
    intent: Get an identity provider
    question: How do I view one identity provider's configuration?
  - id: updateIdentityProvider
    intent: Update an identity provider
    question: How do I rename an existing identity provider?
  - id: deleteIdentityProvider
    intent: Delete an identity provider
    question: How do I remove an identity provider from my organization?
  - id: getApiHeaders
    intent: List API headers in an environment
    question: Which headers are set on APIs in my environment?
  - id: createApiHeader
    intent: Create an API header
    question: How do I add a custom header to all APIs in an environment?
  - id: updateApiHeader
    intent: Update an API header
    question: How do I change the value of an existing API header?
  phrasing_ops: 31
  slug: gravitee-configuration-api
- baseURL: https://cockpit.gravitee.io
  baseurl_source: declared
  description: The Console API from Gravitee — 1 operation(s) for console.
  name: Gravitee Console API
  phrasing_intents:
  - id: getConsoleConfig
    intent: Get the console configuration
    question: What console settings does the management console need to run?
  - id: saveConsoleConfig
    intent: Save the console configuration
    question: How do I set up a custom theme for the console?
  phrasing_ops: 2
  slug: gravitee-console-api
- baseURL: https://cockpit.gravitee.io
  baseurl_source: declared
  description: The Current User API from Gravitee — 12 operation(s) for current user.
  name: Gravitee Current User API
  phrasing_intents:
  - id: getCurrentUser_1
    intent: Get the user logged in to an environment
    question: Which user is currently logged in to my environment?
  - id: updateCurrentUser_1
    intent: Update the user logged in to an environment
    question: How do I change my name or email in the environment I'm signed in to?
  - id: deleteCurrentUser_1
    intent: Delete the user logged in to an environment
    question: How do I delete the user account I'm signed in as in an environment?
  - id: getCurrentUserPicture_1
    intent: Get the avatar of the current user
    question: How do I fetch the current user's avatar image?
  - id: login_1
    intent: Log in to an organization environment
    question: How do I log in to a specific organization environment with my user?
  - id: logoutCurrentUser_1
    intent: Log out of an organization environment
    question: How do I log out from an organization environment session?
  - id: getUserShardingTags_1
    intent: Get sharding tags allowed to the user
    question: Which sharding tags is the current user allowed to access?
  - id: getUserTasks_1
    intent: Get tasks assigned to the current user
    question: What tasks has the current user been assigned?
  phrasing_ops: 16
  slug: gravitee-current-user-api
- baseURL: https://cockpit.gravitee.io
  baseurl_source: declared
  description: The Custom User Fields API from Gravitee — 2 operation(s) for custom user fields.
  name: Gravitee Custom User Fields API
  phrasing_intents:
  - id: getCustomUserFields
    intent: List custom user fields
    question: What custom user fields are defined in my organization?
  - id: createCustomUserField
    intent: Add a custom user field
    question: How do I add a custom field to user profiles?
  - id: updateCustomUserField
    intent: Update a custom user field
    question: Can I rename an existing custom user field?
  - id: deleteCustomUserField
    intent: Delete a custom user field
    question: How do I remove a custom user field?
  phrasing_ops: 4
  slug: gravitee-custom-user-fields-api
- baseURL: https://cockpit.gravitee.io
  baseurl_source: declared
  description: The Dashboards API from Gravitee — 2 operation(s) for dashboards.
  name: Gravitee Dashboards API
  phrasing_intents:
  - id: getDashboards
    intent: List platform dashboards
    question: Which platform dashboards are configured in my environment?
  - id: createDashboard
    intent: Create a platform dashboard
    question: How do I add a new dashboard to an environment?
  - id: getDashboard
    intent: Get a platform dashboard
    question: What does one platform dashboard contain?
  - id: updateDashboard
    intent: Update a platform dashboard
    question: How do I change an existing dashboard's definition?
  - id: deleteDashboard
    intent: Delete a platform dashboard
    question: How do I remove a dashboard I no longer need?
  phrasing_ops: 5
  slug: gravitee-dashboards-api
- baseURL: https://cockpit.gravitee.io
  baseurl_source: declared
  description: The Environment Analytics API from Gravitee — 1 operation(s) for environment analytics.
  name: Gravitee Environment Analytics API
  phrasing_intents:
  - id: getPlatformAnalytics
    intent: Get analytics for an environment
    question: How many requests went through my API environment last month?
  phrasing_ops: 1
  slug: gravitee-environment-analytics-api
- baseURL: https://cockpit.gravitee.io
  baseurl_source: declared
  description: The Environment API from Gravitee — 2 operation(s) for environment.
  name: Gravitee Environment API
  phrasing_intents:
  - id: getEnvironment
    intent: Get an environment's configuration
    question: What identities and settings does an environment have?
  - id: updateEnvironmentIdentities
    intent: Update an environment's identities
    question: How do I change which identities an environment supports?
  phrasing_ops: 2
  slug: gravitee-environment-api
- baseURL: https://cockpit.gravitee.io
  baseurl_source: declared
  description: The Flows API from Gravitee — 3 operation(s) for flows.
  name: Gravitee Flows API
  phrasing_intents:
  - id: hasPolicies
    intent: Check whether flows are configured
    question: Are flows configured for this organization?
  - id: getConfigurationSchemaForm
    intent: Get the flow configuration form schema
    question: What fields does the flow configuration form expect?
  - id: getPlatformFlowSchemaForm
    intent: Get the platform flow schema form
    question: What does the platform-wide flow schema form look like?
  phrasing_ops: 3
  slug: gravitee-flows-api
- baseURL: https://cockpit.gravitee.io
  baseurl_source: declared
  description: The Gateway API from Gravitee — 3 operation(s) for gateway.
  name: Gravitee Gateway API
  phrasing_intents:
  - id: getInstances
    intent: List gateway instances in an environment
    question: Which gateway instances are running in my Gravitee environment?
  - id: getInstance
    intent: Get a gateway instance
    question: How do I check the status of one gateway instance?
  - id: getInstanceMonitoring
    intent: Get monitoring metrics for a gateway instance
    question: How do I pull monitoring metrics for a gateway instance?
  phrasing_ops: 3
  slug: gravitee-gateway-api
- baseURL: https://cockpit.gravitee.io
  baseurl_source: declared
  description: The Group Invitations API from Gravitee — 2 operation(s) for group invitations.
  name: Gravitee Group Invitations API
  phrasing_intents:
  - id: getGroupInvitations
    intent: List a group's pending invitations
    question: Who has been invited to a group and hasn't accepted yet?
  - id: createGroupInvitation
    intent: Invite someone to a group
    question: How do I invite a colleague to join a group?
  - id: updateGroupInvitation
    intent: Update a group invitation
    question: Can I change the email on an invitation I already sent?
  - id: deleteGroupInvitation
    intent: Revoke a group invitation
    question: How do I withdraw an invitation to a group?
  phrasing_ops: 4
  slug: gravitee-group-invitations-api
- baseURL: https://cockpit.gravitee.io
  baseurl_source: declared
  description: The Group Memberships API from Gravitee — 3 operation(s) for group memberships.
  name: Gravitee Group Memberships API
  phrasing_intents:
  - id: getGroupMembers
    intent: List members of an environment group
    question: Who are the members of a group in my environment?
  - id: addOrUpdateGroupMember
    intent: Add or update a member of an organization group
    question: How do I make a user a member of a group in an organization?
  - id: getGroupMembers_1
    intent: List group members with pagination
    question: Can I page through a group's members?
  - id: deleteGroupMember
    intent: Remove a member from a group
    question: How do I remove a user from an environment group?
  phrasing_ops: 4
  slug: gravitee-group-memberships-api
- baseURL: https://cockpit.gravitee.io
  baseurl_source: declared
  description: The Groups API from Gravitee — 3 operation(s) for groups.
  name: Gravitee Groups API
  phrasing_intents:
  - id: getGroups
    intent: List groups in an environment
    question: Which user groups exist in my organization's environment?
  - id: createGroup
    intent: Create a group
    question: How do I create a new user group in an environment?
  - id: getGroup
    intent: Get a group
    question: What are the settings of a specific group?
  - id: updateGroup
    intent: Update a group
    question: How do I rename an existing group?
  - id: deleteGroup
    intent: Delete a group
    question: How do I remove a user group I no longer need?
  - id: getGroupMemberships
    intent: List APIs and applications linked to a group
    question: Which APIs and applications are linked to a group?
  - id: addGroupMember
    intent: Link an API or application to a group
    question: How do I attach an existing API to a group?
  phrasing_ops: 7
  slug: gravitee-groups-api
- baseURL: https://cockpit.gravitee.io
  baseurl_source: declared
  description: The Messages API from Gravitee — 1 operation(s) for messages.
  name: Gravitee Messages API
  phrasing_intents:
  - id: createMessage
    intent: Send a message to users by profile
    question: How do I broadcast a message to users in an environment?
  phrasing_ops: 1
  slug: gravitee-messages-api
- baseURL: https://cockpit.gravitee.io
  baseurl_source: declared
  description: The Metadata API from Gravitee — 2 operation(s) for metadata.
  name: Gravitee Metadata API
  phrasing_intents:
  - id: getMetadatas
    intent: List portal metadata
    question: What metadata is stored in my portal environment?
  - id: updateMetadata
    intent: Update portal metadata
    question: How do I change the value of an existing portal metadata entry?
  - id: createMetadata
    intent: Create portal metadata
    question: How do I add a new metadata entry to the portal?
  - id: deleteMetadata
    intent: Delete portal metadata
    question: How do I remove a portal metadata entry?
  phrasing_ops: 4
  slug: gravitee-metadata-api
- baseURL: https://cockpit.gravitee.io
  baseurl_source: declared
  description: The Notifications API from Gravitee — 2 operation(s) for notifications.
  name: Gravitee Notifications API
  phrasing_intents:
  - id: getNotificationTemplates
    intent: List notification templates
    question: Which notification templates are available for an organization?
  - id: createNotificationTemplate
    intent: Create a notification template
    question: How do I add a new notification template?
  - id: getNotificationTemplate
    intent: Get a notification template
    question: Where are the text templates for email or SMS notifications stored?
  - id: updateNotificationTemplate
    intent: Update a notification template
    question: How do I change the content of an existing notification template?
  phrasing_ops: 4
  slug: gravitee-notifications-api
- baseURL: https://cockpit.gravitee.io
  baseurl_source: declared
  description: The Organization API from Gravitee — 2 operation(s) for organization.
  name: Gravitee Organization API
  phrasing_intents:
  - id: get
    intent: Get an organization
    question: What are the details of an organization?
  - id: update
    intent: Update an organization
    question: How do I rename an organization?
  - id: updateOrganizationIdentities
    intent: Update an organization's identities
    question: How do I change which identity providers an organization can use?
  phrasing_ops: 3
  slug: gravitee-organization-api
- baseURL: https://cockpit.gravitee.io
  baseurl_source: declared
  description: The Organization Groups API from Gravitee — 1 operation(s) for organization groups.
  name: Gravitee Organization Groups API
  phrasing_intents:
  - id: getGroups_1
    intent: List groups in an organization
    question: Which groups exist in my organization?
  phrasing_ops: 1
  slug: gravitee-organization-groups-api
- baseURL: https://cockpit.gravitee.io
  baseurl_source: declared
  description: The Platform Alerts API from Gravitee — 5 operation(s) for platform alerts.
  name: Gravitee Platform Alerts API
  phrasing_intents:
  - id: getPlatformAlerts
    intent: List platform alerts
    question: Which platform alerts are configured in my environment?
  - id: createPlatformAlert
    intent: Create a platform alert
    question: How do I create a new platform alert for a reference?
  - id: getPlatformAlertsAnalytics_1
    intent: Get platform alert analytics
    question: How many platform alerts fired in a date range?
  - id: getPlatformAlertStatus
    intent: Get platform alerting status
    question: Is platform alerting enabled in my environment?
  - id: updatePlatformAlert
    intent: Update a platform alert
    question: How do I change the severity of an existing platform alert?
  - id: associatePlatformAlert
    intent: Associate a platform alert with references
    question: How do I attach a platform alert to several APIs or applications?
  - id: deletePlatformAlert
    intent: Delete a platform alert
    question: How do I remove a platform alert I no longer need?
  - id: getPlatformAlertEvents
    intent: List events for a platform alert
    question: What events has a particular platform alert fired?
  phrasing_ops: 8
  slug: gravitee-platform-alerts-api
- baseURL: https://cockpit.gravitee.io
  baseurl_source: declared
  description: The Platform Analytics API from Gravitee — 1 operation(s) for platform analytics.
  name: Gravitee Platform Analytics API
  phrasing_intents:
  - id: getPlatformAnalytics_1
    intent: Get platform analytics
    question: How many requests has my platform received over a time range?
  phrasing_ops: 1
  slug: gravitee-platform-analytics-api
- baseURL: https://cockpit.gravitee.io
  baseurl_source: declared
  description: The Platform Events API from Gravitee — 1 operation(s) for platform events.
  name: Gravitee Platform Events API
  phrasing_intents:
  - id: getPlatformEvents
    intent: List platform events
    question: What platform events happened in my organization's environment?
  phrasing_ops: 1
  slug: gravitee-platform-events-api
- baseURL: https://cockpit.gravitee.io
  baseurl_source: declared
  description: The Platform Logs API from Gravitee — 3 operation(s) for platform logs.
  name: Gravitee Platform Logs API
  phrasing_intents:
  - id: getPlatformLogs
    intent: List platform logs
    question: How do I see the platform logs for an environment?
  - id: exportPlatformLogsAsCSV
    intent: Export platform logs as CSV
    question: Can I export platform logs to a CSV file?
  - id: getPlatformLog
    intent: Get a platform log entry
    question: How do I read one platform log entry?
  phrasing_ops: 3
  slug: gravitee-platform-logs-api
- baseURL: https://cockpit.gravitee.io
  baseurl_source: declared
  description: The Platform Tickets API from Gravitee — 4 operation(s) for platform tickets.
  name: Gravitee Platform Tickets API
  phrasing_intents:
  - id: getTickets
    intent: List platform tickets in the legacy platform path
    question: How do I list platform tickets through the older platform tickets path?
  - id: createPlatformTicket
    intent: Open a platform ticket in the legacy platform path
    question: How do I open a platform ticket through the older platform tickets path?
  - id: getTicket
    intent: Get a platform ticket in the legacy platform path
    question: How do I read one platform ticket through the older platform tickets path?
  - id: getTickets_1
    intent: List platform tickets in the current tickets path
    question: How do I list platform tickets through the current tickets path?
  - id: createPlatformTicket_1
    intent: Open a platform ticket in the current tickets path
    question: How do I open a platform ticket through the current tickets path?
  - id: getTicket_1
    intent: Get a platform ticket in the current tickets path
    question: How do I read one current ticket?
  phrasing_ops: 6
  slug: gravitee-platform-tickets-api
- baseURL: https://cockpit.gravitee.io
  baseurl_source: declared
  description: The Portal API from Gravitee — 3 operation(s) for portal.
  name: Gravitee Portal API
  phrasing_intents:
  - id: getPortalConfig
    intent: Get the portal configuration
    question: How do I read the portal settings for an environment?
  - id: savePortalConfig
    intent: Save the portal configuration
    question: How do I change the portal's branding or email settings?
  - id: getSocialIdentityProviders
    intent: List social identity providers (legacy path)
    question: Which social login providers are configured on the portal?
  - id: getSocialIdentityProviders_1
    intent: List social identity providers (org path)
    question: What social login providers are set up at the organization level?
  phrasing_ops: 4
  slug: gravitee-portal-api
- baseURL: https://cockpit.gravitee.io
  baseurl_source: declared
  description: The Portal APIs API from Gravitee — 1 operation(s) for portal apis.
  name: Gravitee Portal APIs API
  phrasing_intents:
  - id: searchPortalApis
    intent: Search the portal's APIs
    question: How do I find APIs published on the portal?
  phrasing_ops: 1
  slug: gravitee-portal-apis-api
- baseURL: https://cockpit.gravitee.io
  baseurl_source: declared
  description: The Portal entrypoints API from Gravitee — 1 operation(s) for portal entrypoints.
  name: Gravitee Portal entrypoints API
  phrasing_intents:
  - id: getPortalEntrypoints
    intent: List portal entrypoints
    question: Which entrypoints are configured for my portal?
  phrasing_ops: 1
  slug: gravitee-portal-entrypoints-api
- baseURL: https://cockpit.gravitee.io
  baseurl_source: declared
  description: The Portal Media API from Gravitee — 3 operation(s) for portal media.
  name: Gravitee Portal Media API
  slug: gravitee-portal-media-api
- baseURL: https://cockpit.gravitee.io
  baseurl_source: declared
  description: The Portal Notifications API from Gravitee — 2 operation(s) for portal notifications.
  name: Gravitee Portal Notifications API
  phrasing_intents:
  - id: getPortalNotificationSettings
    intent: Get the portal notification settings
    question: Which email and webhook hooks are configured for notifications in my environment?
  - id: updatePortalNotificationSettings
    intent: Update the portal notification settings
    question: How do I change the email and webhook hooks for portal notifications?
  - id: createPortalNotificationSetting
    intent: Create a notification setting
    question: How do I add a new notification setting to an environment?
  - id: updateGenericNotificationSettings
    intent: Update a notification setting
    question: How do I edit an existing notification setting?
  - id: deleteNotificationSettings
    intent: Delete a notification setting
    question: How do I remove a notification setting?
  phrasing_ops: 5
  slug: gravitee-portal-notifications-api
- baseURL: https://cockpit.gravitee.io
  baseurl_source: declared
  description: The Portal Pages API from Gravitee — 6 operation(s) for portal pages.
  name: Gravitee Portal Pages API
  phrasing_intents:
  - id: getPortalPages
    intent: List portal pages
    question: What pages exist in my portal environment?
  - id: createPortalPage
    intent: Create a portal page
    question: How do I add a new page to the portal?
  - id: fetchAllPortalPages
    intent: Refresh all portal pages
    question: How do I pull fresh content for every portal page at once?
  - id: updateImportedPortalPageFromFiles
    intent: Import pages from files
    question: How do I overwrite imported pages with files from my source?
  - id: importPortalPageFromFiles
    intent: Import pages from a file
    question: How do I import portal pages from a file into an environment?
  - id: getPortalPage
    intent: Get a portal page
    question: How do I read a single portal page by its id?
  - id: updatePortalPage
    intent: Update a portal page
    question: How do I rename or republish an existing portal page?
  - id: deletePortalPage
    intent: Delete a portal page
    question: How do I remove a page from the portal?
  phrasing_ops: 12
  slug: gravitee-portal-pages-api
- baseURL: https://cockpit.gravitee.io
  baseurl_source: declared
  description: The Promotion API from Gravitee — 2 operation(s) for promotion.
  name: Gravitee Promotion API
  phrasing_intents:
  - id: getPromotionTargets
    intent: List promotion targets for an environment
    question: Which environments can a promotion target in an environment?
  - id: processPromotion
    intent: Accept or reject an API promotion
    question: How do I accept or reject an API promotion?
  phrasing_ops: 2
  slug: gravitee-promotion-api
- baseURL: https://cockpit.gravitee.io
  baseurl_source: declared
  description: The Promotions API from Gravitee — 1 operation(s) for promotions.
  name: Gravitee Promotions API
  phrasing_intents:
  - id: searchPromotions
    intent: Search an API promotion
    question: Is a particular API promoted to an organization?
  phrasing_ops: 1
  slug: gravitee-promotions-api
- baseURL: https://cockpit.gravitee.io
  baseurl_source: declared
  description: The Roles API from Gravitee — 10 operation(s) for roles.
  name: Gravitee Roles API
  phrasing_intents:
  - id: getRoleScopes
    intent: List role scopes for an organization
    question: Which role scopes exist in my organization?
  - id: getRoles
    intent: List roles in an organization scope
    question: What roles are defined for a given scope in my organization?
  - id: createRole
    intent: Create a role in an organization scope
    question: How do I create a new role in my organization's scope?
  - id: getRole
    intent: Get a role in an organization scope
    question: What permissions does a specific role in my organization have?
  - id: updateRole
    intent: Update a role in an organization scope
    question: How do I change the permissions of an existing role in my organization?
  - id: deleteRole
    intent: Delete a role in an organization scope
    question: How do I remove a role I no longer need in my organization?
  - id: getUsersPerRole
    intent: List users with a role in an organization scope
    question: Who holds a particular role in my organization?
  - id: addRoleToUser
    intent: Assign a role to a user in an organization scope
    question: How do I give a user a role in my organization?
  phrasing_ops: 18
  slug: gravitee-roles-api
- baseURL: https://cockpit.gravitee.io
  baseurl_source: declared
  description: The Settings API from Gravitee — 2 operation(s) for settings.
  name: Gravitee Settings API
  phrasing_intents:
  - id: getPortalSettings
    intent: Get an environment's portal settings
    question: What analytics, email and theme settings are configured for my portal environment?
  - id: savePortalSettings
    intent: Save an environment's portal settings
    question: How do I change the portal theme or email settings for an environment?
  - id: getConsoleSettings
    intent: Get an organization's console settings
    question: What console theme and email settings are configured for my organization?
  - id: saveConsoleSettings
    intent: Save an organization's console settings
    question: How do I change the console theme or email settings for my organization?
  phrasing_ops: 4
  slug: gravitee-settings-api
- baseURL: https://cockpit.gravitee.io
  baseurl_source: declared
  description: The Subscription API from Gravitee — 1 operation(s) for subscription.
  name: Gravitee Subscription API
  phrasing_intents:
  - id: getUserSubscriptions
    intent: List my API subscriptions
    question: Which plans have I subscribed to in an environment?
  phrasing_ops: 1
  slug: gravitee-subscription-api
- baseURL: https://cockpit.gravitee.io
  baseurl_source: declared
  description: The Tenants API from Gravitee — 4 operation(s) for tenants.
  name: Gravitee Tenants API
  phrasing_intents:
  - id: getTenants
    intent: List tenants in an organization
    question: Which tenants are configured in my organization?
  - id: updateTenants
    intent: Update an organization's tenants
    question: How do I change the tenants configured for an organization?
  - id: createTenants
    intent: Create tenants in an organization
    question: Can I add a new tenant to an organization?
  - id: deleteTenant
    intent: Delete a tenant from an organization
    question: How do I remove a tenant from an organization?
  - id: getTenants_1
    intent: List tenants in an environment
    question: Which tenants are configured in a specific environment?
  - id: updateTenants_1
    intent: Update an environment's tenants
    question: How do I change the tenants configured for an environment?
  - id: createTenants_1
    intent: Create tenants in an environment
    question: Can I add a new tenant to an environment?
  - id: deleteTenant_1
    intent: Delete a tenant from an environment
    question: How do I remove a tenant from an environment?
  phrasing_ops: 8
  slug: gravitee-tenants-api
- baseURL: https://cockpit.gravitee.io
  baseurl_source: declared
  description: The Themes API from Gravitee — 7 operation(s) for themes.
  name: Gravitee Themes API
  phrasing_intents:
  - id: createTheme
    intent: Create a custom theme
    question: How do I upload a logo and background image for a custom theme?
  - id: getTheme
    intent: Get a theme's definition
    question: What colors and logo does a theme use?
  - id: updateTheme
    intent: Update a theme
    question: How do I change the colors of an existing theme?
  - id: deleteTheme
    intent: Delete a theme
    question: How do I remove a theme I no longer use?
  - id: getThemeBackground
    intent: Get a theme's background image
    question: What background image is set on a theme?
  - id: getFavicon
    intent: Get a theme's favicon
    question: What favicon does a theme use?
  - id: getThemeLogo
    intent: Get a theme's logo
    question: What logo is shown on a theme?
  - id: getLogoLight
    intent: Get an optional logo for a theme
    question: Can I fetch the light version of an optional logo for a theme?
  phrasing_ops: 9
  slug: gravitee-themes-api
- baseURL: https://cockpit.gravitee.io
  baseurl_source: declared
  description: The Top APIs API from Gravitee — 2 operation(s) for top apis.
  name: Gravitee Top APIs API
  phrasing_intents:
  - id: getTopApis
    intent: List the APIs shown on the portal home
    question: Which APIs appear at the top of my portal home page?
  - id: updateTopApi
    intent: Update the portal's top APIs
    question: How do I change which APIs appear at the top of the developer portal?
  - id: createTopApi
    intent: Add an API to the portal home top list
    question: Can I add one API to the top of the portal home?
  - id: deleteTopApi
    intent: Remove an API from the portal home top list
    question: How do I take an API off the top of the portal home?
  phrasing_ops: 4
  slug: gravitee-top-apis-api
- baseURL: https://cockpit.gravitee.io
  baseurl_source: declared
  description: The User Registration API from Gravitee — 4 operation(s) for user registration.
  name: Gravitee User Registration API
  phrasing_intents:
  - id: registerUser
    intent: Register a user in an environment
    question: How do I register a new user in a specific environment?
  - id: finalizeUserRegistration
    intent: Complete a user registration with a password
    question: How do I set a password for a user after they've been registered?
  - id: registerUser_1
    intent: Register a user in an organization
    question: Can I register a user for an organization without an environment?
  - id: finalizeUserRegistration_1
    intent: Complete organization-level user registration
    question: How do I finish a user registration at the organization level?
  phrasing_ops: 4
  slug: gravitee-user-registration-api
- baseURL: https://cockpit.gravitee.io
  baseurl_source: declared
  description: The User Tokens API from Gravitee — 8 operation(s) for user tokens.
  name: Gravitee User Tokens API
  phrasing_intents:
  - id: getTokens_1
    intent: List my personal tokens (org-level)
    question: Which personal tokens have I issued at the organization level?
  - id: createTokens_1
    intent: Create a personal API token for an organization
    question: How do I generate a personal token for my organization in Gravitee?
  - id: revokeAllTokens_1
    intent: Revoke all my personal tokens (org-level)
    question: Can I revoke every personal token I hold in an environment?
  - id: revokeToken_1
    intent: Revoke one of my personal tokens (org-level)
    question: How do I revoke a single personal token I issued?
  - id: getUserTokens
    intent: List another user's personal tokens
    question: Can I list the personal tokens of a different user?
  - id: createToken
    intent: Create a personal token for another user
    question: How do I create a personal token on behalf of a different user?
  - id: revokeToken_2
    intent: Revoke one of another user's personal tokens
    question: Can I revoke a personal token issued by a different user?
  - id: getTokens
    intent: List my personal tokens in an organization
    question: Which personal tokens have I generated for my organization?
  phrasing_ops: 14
  slug: gravitee-user-tokens-api
- baseURL: https://cockpit.gravitee.io
  baseurl_source: declared
  description: The 🧪 V4 - API Plans API from Gravitee — 6 operation(s) for 🧪 v4 - api plans.
  name: Gravitee 🧪 V4 - API Plans API
  phrasing_intents:
  - id: getApiPlans_1
    intent: List plans for an API
    question: What plans are available for an API in my environment?
  - id: createApiPlan_1
    intent: Create an API plan
    question: How do I create a new plan for an API?
  - id: getApiPlan_1
    intent: Get an API plan
    question: What flows and status does one API plan have?
  - id: updateApiPlan_1
    intent: Update an API plan
    question: How do I change the description and order of an API plan?
  - id: deleteApiPlan_1
    intent: Delete an API plan
    question: How do I delete a plan I no longer offer?
  - id: closeApiPlan_1
    intent: Close an API plan
    question: How do I close a plan so it stops accepting new subscriptions?
  - id: deprecateApiPlan_1
    intent: Deprecate an API plan
    question: How do I deprecate a plan so new subscribers are blocked?
  - id: depreciateApiPlan_1
    intent: 'Deprecated: use _deprecate'
    question: Is there a deprecated endpoint for deprecating an API plan?
  phrasing_ops: 9
  slug: gravitee-v4-api-plans-api
- baseURL: https://cockpit.gravitee.io
  baseurl_source: declared
  description: The 🧪 V4 - APIs API from Gravitee — 4 operation(s) for 🧪 v4 - apis.
  name: Gravitee 🧪 V4 - APIs API
  phrasing_intents:
  - id: createApi_1
    intent: Create an API in the v4 API catalog
    question: How do I create a new API through the v4 API catalog?
  - id: getApi_1
    intent: Get an API from the v4 API catalog
    question: How do I look up an API in the v4 API catalog by ID?
  - id: updateApi_1
    intent: Update an API in the v4 API catalog
    question: How do I change the listeners or endpoints of an API in the v4 API catalog?
  - id: doApiLifecycleAction_1
    intent: Manage an API's lifecycle in the v4 API catalog
    question: How do I publish or retire an API in the v4 API catalog?
  - id: deleteApi_1
    intent: Delete an API from the v4 API catalog
    question: How do I delete an API from the v4 API catalog?
  - id: deployApi_1
    intent: Deploy an API to gateway instances
    question: How do I deploy an API to the gateway instances?
  - id: getApiGroupsWithMembers_1
    intent: List API groups with their members
    question: Which groups and their members are attached to an API?
  phrasing_ops: 7
  slug: gravitee-v4-apis-api
- baseURL: https://cockpit.gravitee.io
  baseurl_source: declared
  description: The 🧪 V4 - Endpoints API from Gravitee — 1 operation(s) for 🧪 v4 - endpoints.
  name: Gravitee 🧪 V4 - Endpoints API
  phrasing_intents:
  - id: getEndpoints
    intent: List endpoint plugins
    question: Which endpoint plugins are available in my environment?
  phrasing_ops: 1
  slug: gravitee-v4-endpoints-api
- baseURL: https://cockpit.gravitee.io
  baseurl_source: declared
  description: The 🧪 V4 - Entrypoints API from Gravitee — 9 operation(s) for 🧪 v4 - entrypoints.
  name: Gravitee 🧪 V4 - Entrypoints API
  phrasing_intents:
  - id: getEntrypoint_2
    intent: Get an entrypoint (v4)
    question: How do I read an entrypoint's configuration in the v4 API?
  - id: getEntrypointDoc
    intent: Get an entrypoint's documentation (v4)
    question: Where do I find the documentation for an entrypoint in the v4 API?
  - id: getEntrypointSchema
    intent: Get an entrypoint's schema (v4)
    question: What does the v4 entrypoint schema look like?
  - id: getEntrypointSubscriptionSchema
    intent: Get an entrypoint's subscription schema
    question: What fields does a subscription to an entrypoint need?
  - id: getEntrypoints_2
    intent: List entrypoint plugins (v4)
    question: Which entrypoint plugins are available in the v4 API?
  - id: getEntrypoint_3
    intent: Get an entrypoint (v4, entrypoints path)
    question: How do I read an entrypoint using the entrypoints path in v4?
  - id: getEntrypointDoc_1
    intent: Get an entrypoint's documentation (v4, entrypoints path)
    question: Where do I find entrypoint documentation using the entrypoints path in v4?
  - id: getEntrypointSchema_1
    intent: Get an entrypoint's schema (v4, entrypoints path)
    question: What does the v4 entrypoint schema look like when fetched via the entrypoints path?
  phrasing_ops: 9
  slug: gravitee-v4-entrypoints-api
- baseURL: https://cockpit.gravitee.io
  baseurl_source: declared
  description: The Alerts API from Gravitee — 4 operation(s) for alerts.
  name: Gravitee Alerts API
  phrasing_intents:
  - id: listAlertNotifiers
    intent: List a domain's alert notifiers
    question: Which alert notifiers are configured for my domain?
  - id: createAlertNotifier
    intent: Create an alert notifier
    question: How do I add a new email or webhook alert notifier to a domain?
  - id: getAlertNotifier
    intent: Get an alert notifier
    question: What configuration does one alert notifier have?
  - id: deleteAlertNotifier
    intent: Delete an alert notifier
    question: How do I remove an alert notifier from a domain?
  - id: patchAlertNotifier
    intent: Update an alert notifier
    question: Can I rename or disable an existing alert notifier?
  - id: listAlertTriggers
    intent: List a domain's alert triggers
    question: Which alert triggers are active on my domain?
  - id: updateAlertTriggers
    intent: Update several alert triggers at once
    question: Can I change many alert triggers in one request?
  - id: getAlertMetrics
    intent: Get alert metrics for an environment
    question: How many alerts fired in my environment last week?
  phrasing_ops: 8
  slug: gravitee-alerts-api
- baseURL: https://cockpit.gravitee.io
  baseurl_source: declared
  description: Manage APIs (v2 and v4 message-oriented APIs)
  name: Gravitee APIs API
  phrasing_intents:
  - id: listApis
    intent: List APIs in an environment
    question: Which APIs are published in an environment?
  - id: createApi
    intent: Create an API in an environment
    question: How do I create a new API in an environment?
  - id: importSwaggerApi
    intent: Import an API from an OpenAPI/Swagger document
    question: Can I import an API from an OpenAPI or Swagger document?
  - id: importApiDefinition
    intent: Import an API from a Gravitee definition
    question: How do I import an API from a Gravitee definition file?
  - id: searchApis
    intent: Search APIs in an environment
    question: Can I search APIs in an environment by a query?
  - id: getApi
    intent: Get an API by identifier
    question: How do I look up one API by its identifier?
  - id: updateApi
    intent: Update an API
    question: Can I rename an existing API or change its state?
  - id: deleteApi
    intent: Delete an API
    question: How do I delete an API I no longer need?
  phrasing_ops: 50
  slug: gravitee-apis-api
- baseURL: https://cockpit.gravitee.io
  baseurl_source: declared
  description: Manage consumer applications
  name: Gravitee Applications API
  phrasing_intents:
  - id: listApplications
    intent: List applications in an environment
    question: Which applications exist in an environment?
  - id: createApplication
    intent: Create an application in an environment
    question: How do I create an application in an environment?
  - id: getApplication
    intent: Get an application in an environment
    question: What are the details of an application in an environment?
  - id: getApplications
    intent: List applications across an organization
    question: Which applications can I see across my organization?
  - id: createApplication
    intent: Create an application in an organization
    question: How do I create an application at the organization level?
  - id: getApplicationsPaged
    intent: List applications across an organization with paging
    question: Can I page through all applications across my organization?
  - id: getApplicationHooks
    intent: List application hooks available in an environment
    question: Which application hooks can I configure in an environment?
  - id: getApplication
    intent: Get an application in an organization
    question: What are the details of an application in an organization?
  phrasing_ops: 16
  slug: gravitee-applications-api
- baseURL: https://cockpit.gravitee.io
  baseurl_source: declared
  description: The Audit API from Gravitee — 8 operation(s) for audit.
  name: Gravitee Audit API
  phrasing_intents:
  - id: listOrganizationAudits
    intent: List audit logs for an organization
    question: Who logged in to my organization and when?
  - id: getOrganizationAudit
    intent: Get one organization audit log
    question: What happened in a specific organization audit?
  - id: listDomainAudits
    intent: List audit logs for a security domain
    question: Who changed settings in a security domain?
  - id: getDomainAudit
    intent: Get one domain audit log
    question: What did a specific user do in a security domain?
  - id: getAudits
    intent: List audit logs for an environment
    question: Who created or deleted APIs in my environment?
  - id: getAuditEvents
    intent: List audit event types for an organization
    question: Which audit event types can I report on for an organization?
  - id: getAudits_1
    intent: Retrieve audit logs for an environment
    question: Can I see the audit trail of activities in a shared environment?
  - id: getAuditEvents_1
    intent: List audit event types for an environment
    question: Which audit event types can I report on for a specific environment?
  phrasing_ops: 8
  slug: gravitee-audit-api
- baseURL: https://cockpit.gravitee.io
  baseurl_source: declared
  description: The Entry Points API from Gravitee — 6 operation(s) for entry points.
  name: Gravitee Entry Points API
  phrasing_intents:
  - id: listEntrypoints
    intent: List sharding entrypoints
    question: Which sharding entrypoints exist in my organization?
  - id: createEntrypoint
    intent: Create a sharding entrypoint
    question: How do I add a new sharding entrypoint to an organization?
  - id: getEntrypoint
    intent: Get a sharding entrypoint
    question: What URL and tags does a specific sharding entrypoint have?
  - id: updateEntrypoint
    intent: Update a sharding entrypoint
    question: Can I change the URL of an existing sharding entrypoint?
  - id: deleteEntrypoint
    intent: Delete a sharding entrypoint
    question: How do I remove a sharding entrypoint from an organization?
  - id: getEntrypoints
    intent: List platform entrypoints
    question: What platform entrypoints are configured for my organization?
  - id: updateEntrypoint
    intent: Update a platform entrypoint
    question: Can I change the value of an existing platform entrypoint?
  - id: createEntrypoint
    intent: Create a platform entrypoint
    question: How do I add a new platform entrypoint to an organization?
  phrasing_ops: 15
  slug: gravitee-entry-points-api
- baseURL: https://cockpit.gravitee.io
  baseurl_source: declared
  description: The Newsletter API from Gravitee — 6 operation(s) for newsletter.
  name: Gravitee Newsletter API
  phrasing_intents:
  - id: subscribeNewsletter
    intent: Subscribe the current user to the newsletter
    question: How do I sign up for the Gravitee newsletter as the logged-in user?
  - id: getTaglines
    intent: Get taglines for the newsletter
    question: What taglines are available to use in the newsletter?
  - id: subscribeNewsletterToCurrentUser_1
    intent: Subscribe a user to the newsletter in an environment
    question: How do I subscribe the signed-in user to the Gravitee newsletter in a specific environment?
  - id: getTaglines_1
    intent: Get taglines for the newsletter in an org and env
    question: What taglines can I use in the newsletter for a given organization and environment?
  - id: subscribeNewsletterToCurrentUser
    intent: Subscribe a user to the newsletter in an organization
    question: How do I subscribe the logged-in user to the newsletter for my organization?
  - id: getTaglines
    intent: Get taglines for the newsletter in an org
    question: What taglines are available to use in the newsletter for one organization?
  phrasing_ops: 6
  slug: gravitee-newsletter-api
- baseURL: https://cockpit.gravitee.io
  baseurl_source: declared
  description: The Organizations API from Gravitee — 10 operation(s) for organizations.
  name: Gravitee Organizations API
  phrasing_intents:
  - id: listEnvironments
    intent: List environments in an organization
    question: Which environments exist in my organization?
  - id: getMemberPermissions
    intent: List an environment member's permissions
    question: What permissions does a member have on an environment?
  - id: listOrganizationMembers
    intent: List members of an organization
    question: Who are the members of my organization?
  - id: addOrUpdateOrganizationMember
    intent: Add or update an organization member
    question: How do I add a new person to my organization?
  - id: removeOrganizationMember
    intent: Remove a member from an organization
    question: How do I remove someone from my organization?
  - id: getOrganizationSettings
    intent: Get an organization's settings
    question: What are the main settings of my organization?
  - id: patchOrganizationSettings
    intent: Update an organization's settings
    question: How do I change the platform settings for my organization?
  - id: getEnvironments
    intent: List environments in my organization
    question: Which environments exist inside my organization?
  phrasing_ops: 12
  slug: gravitee-organizations-api
- baseURL: https://cockpit.gravitee.io
  baseurl_source: declared
  description: Manage plans (Keyless, API Key, OAuth2, JWT, mTLS, Push)
  name: Gravitee Plans API
  phrasing_intents:
  - id: listApiPlans
    intent: List the plans on an API
    question: What subscription plans are available on an API?
  - id: createApiPlan
    intent: Create a subscription plan on an API
    question: How do I add a new subscription plan to an API?
  - id: getApiPlan
    intent: Get a subscription plan on an API
    question: How do I look up one subscription plan on an API?
  - id: updateApiPlan
    intent: Update a subscription plan on an API
    question: Can I change the status or characteristics of an existing plan?
  - id: publishApiPlan
    intent: Publish a subscription plan
    question: How do I make a subscription plan live for developers?
  - id: closeApiPlan
    intent: Close a subscription plan
    question: How do I stop developers from subscribing to a plan?
  - id: getPlansConfiguration
    intent: List the plan types available in an environment
    question: Which plan types can I create in an environment?
  phrasing_ops: 7
  slug: gravitee-plans-api
- baseURL: https://cockpit.gravitee.io
  baseurl_source: declared
  description: Discover policies, endpoints, entrypoints, and resources installed in the gateway
  name: Gravitee Plugins API
  phrasing_intents:
  - id: listEndpointPlugins
    intent: List endpoint plugins
    question: Which endpoint plugins are available for my APIs?
  - id: getEndpointPlugin
    intent: Get an endpoint plugin
    question: How do I look up one endpoint plugin by its ID?
  - id: listEntrypointPlugins
    intent: List entrypoint plugins
    question: Which entrypoint plugins are installed?
  - id: listPolicyPlugins
    intent: List policy plugins
    question: Which policy plugins are available?
  - id: getPolicyPlugin
    intent: Get a policy plugin
    question: How do I look up one policy plugin by its ID?
  - id: listResourcePlugins
    intent: List resource plugins
    question: Which resource plugins are available?
  - id: getConnectors
    intent: List connector plugins in an environment
    question: Which connector plugins are installed in my environment?
  - id: getConnector
    intent: Get a connector plugin
    question: How do I look up one connector plugin by its name?
  phrasing_ops: 29
  slug: gravitee-plugins-api
- baseURL: https://cockpit.gravitee.io
  baseurl_source: declared
  description: The sharding-tags API from Gravitee — 6 operation(s) for sharding-tags.
  name: Gravitee Sharding Tags API
  phrasing_intents:
  - id: listShardingTags
    intent: List sharding tags for an organization
    question: Which sharding tags are defined for my organization?
  - id: createShardingTag
    intent: Create a sharding tag in an organization
    question: How do I create a sharding tag for one organization?
  - id: getTag
    intent: Get a sharding tag by name
    question: What does a particular sharding tag contain?
  - id: updateTag
    intent: Update a sharding tag
    question: Can I rename an existing sharding tag?
  - id: deleteTag
    intent: Delete a sharding tag
    question: How do I remove a sharding tag from an organization?
  - id: getTags
    intent: List an organization's sharding tags
    question: What sharding tags have been defined in my organization?
  - id: createTag
    intent: Create a sharding tag via the org configuration
    question: How do I define a new sharding tag under my organization's configuration settings?
  - id: getTag
    intent: Get one sharding tag from org configuration
    question: What is stored for a single sharding tag in my organization's configuration?
  phrasing_ops: 15
  slug: gravitee-sharding-tags-api
- baseURL: https://cockpit.gravitee.io
  baseurl_source: declared
  description: The User Notifications API from Gravitee — 6 operation(s) for user notifications.
  name: Gravitee User Notifications API
  phrasing_intents:
  - id: listNotifications
    intent: List my notifications
    question: What notifications have I received?
  - id: markNotificationAsRead
    intent: Mark a notification as read
    question: How do I mark a notification as read?
  - id: getUserNotifications_1
    intent: List notifications for an environment
    question: What notifications are waiting for me in a specific environment?
  - id: deleteAllUserNotifications_1
    intent: Delete all notifications for an environment
    question: How do I clear all my notifications in one environment?
  - id: deleteUserNotification_1
    intent: Delete one notification for an environment
    question: Can I delete a single notification in an environment?
  - id: getUserNotifications
    intent: List my notifications across an organization
    question: What notifications have I received across my organization?
  - id: deleteAllUserNotifications
    intent: Clear all my notifications in an organization
    question: How do I wipe every notification I have at the organization level in one go?
  - id: deleteUserNotification
    intent: Delete one notification from my organization inbox
    question: How do I remove a single notification from my organization-level notification list?
  phrasing_ops: 8
  slug: gravitee-user-notifications-api
- baseURL: https://cockpit.gravitee.io
  baseurl_source: declared
  description: Manage Gravitee users
  name: Gravitee Users API
  phrasing_intents:
  - id: listUserApis
    intent: List the APIs a user owns
    question: Which APIs has a given user created in my Gravitee environment?
  - id: listUserApplications
    intent: List the applications a user owns
    question: Which applications has a user registered in my environment?
  - id: searchUsers
    intent: Search users with the search engine
    question: How do I find users in an organization's environment with the search engine?
  - id: getAllUsers
    intent: List users in an environment (search engine)
    question: Can I list users in an environment using the search engine?
  - id: createUser
    intent: Create a user in an environment
    question: How do I add a new developer to my Gravitee environment?
  - id: getUser
    intent: Get a user in an environment
    question: What are the details of a user in a specific environment?
  - id: deleteUser
    intent: Delete a user from an environment
    question: How do I remove a developer from my environment?
  - id: validateRegistration
    intent: Accept or reject a user registration
    question: How do I approve a new user's registration in an environment?
  phrasing_ops: 26
  slug: gravitee-users-api
artifact_total: 247
collections:
- collection_type: postman
  name: Gravitee.io - Access Management alerts API
  slug: postman-gravitee-alerts-api
- collection_type: postman
  name: Gravitee.io - Access Management alerts Analytics API
  slug: postman-gravitee-analytics-api
- collection_type: postman
  name: Gravitee.io - Access Management alerts API Products API
  slug: postman-gravitee-api-products-api
- collection_type: postman
  name: Gravitee.io - Access Management alerts APIs API
  slug: postman-gravitee-apis-api
- collection_type: postman
  name: Gravitee.io - Access Management alerts application API
  slug: postman-gravitee-application-api
- collection_type: postman
  name: Gravitee.io - Access Management alerts Applications API
  slug: postman-gravitee-applications-api
- collection_type: postman
  name: Gravitee.io - Access Management alerts audit API
  slug: postman-gravitee-audit-api
- collection_type: postman
  name: Gravitee.io - Access Management alerts Authentication Device Notifier API
  slug: postman-gravitee-authentication-device-notifier-api
- collection_type: postman
  name: Gravitee.io - Access Management alerts Authorization Engine API
  slug: postman-gravitee-authorization-engine-api
- collection_type: postman
  name: Gravitee.io - Access Management alerts Bot Detection API
  slug: postman-gravitee-bot-detection-api
- collection_type: postman
  name: Gravitee.io - Access Management alerts Certificate API
  slug: postman-gravitee-certificate-api
- collection_type: postman
  name: Gravitee.io - Access Management alerts data-sources API
  slug: postman-gravitee-data-sources-api
- collection_type: postman
  name: Gravitee.io - Access Management alerts dataPlane API
  slug: postman-gravitee-dataplane-api
- collection_type: postman
  name: Gravitee.io - Access Management alerts Device Identifier API
  slug: postman-gravitee-device-identifier-api
- collection_type: postman
  name: Gravitee.io - Access Management alerts device identifiers API
  slug: postman-gravitee-device-identifiers-api
- collection_type: postman
  name: Gravitee.io - Access Management alerts devices API
  slug: postman-gravitee-devices-api
- collection_type: postman
  name: Gravitee.io - Access Management alerts dictionary API
  slug: postman-gravitee-dictionary-api
- collection_type: postman
  name: Gravitee.io - Access Management alerts domain API
  slug: postman-gravitee-domain-api
- collection_type: postman
  name: Gravitee.io - Access Management alerts email API
  slug: postman-gravitee-email-api
- collection_type: postman
  name: Gravitee.io - Access Management alerts entrypoints API
  slug: postman-gravitee-entrypoints-api
- collection_type: postman
  name: Gravitee.io - Access Management alerts Extension Grant API
  slug: postman-gravitee-extension-grant-api
- collection_type: postman
  name: Gravitee.io - Access Management alerts Factor API
  slug: postman-gravitee-factor-api
- collection_type: postman
  name: Gravitee.io - Access Management alerts flow API
  slug: postman-gravitee-flow-api
- collection_type: postman
  name: Gravitee.io - Access Management alerts form API
  slug: postman-gravitee-form-api
- collection_type: postman
  name: Gravitee.io - Access Management alerts group API
  slug: postman-gravitee-group-api
- collection_type: postman
  name: Gravitee.io - Access Management alerts Identity Provider API
  slug: postman-gravitee-identity-provider-api
- collection_type: postman
  name: Gravitee.io - Access Management alerts Installation API
  slug: postman-gravitee-installation-api
- collection_type: postman
  name: Gravitee.io - Access Management alerts Logs API
  slug: postman-gravitee-logs-api
- collection_type: postman
  name: Gravitee.io - Access Management alerts Newsletter API
  slug: postman-gravitee-newsletter-api
- collection_type: postman
  name: Gravitee.io - Access Management alerts Notifier API
  slug: postman-gravitee-notifier-api
- collection_type: postman
  name: Gravitee.io - Access Management alerts Organizations API
  slug: postman-gravitee-organizations-api
- collection_type: postman
  name: Gravitee.io - Access Management alerts Password Policy API
  slug: postman-gravitee-password-policy-api
- collection_type: postman
  name: Gravitee.io - Access Management alerts Plans API
  slug: postman-gravitee-plans-api
- collection_type: postman
  name: Gravitee.io - Access Management alerts platform API
  slug: postman-gravitee-platform-api
- collection_type: postman
  name: Gravitee.io - Access Management alerts Plugin API
  slug: postman-gravitee-plugin-api
- collection_type: postman
  name: Gravitee.io - Access Management alerts Plugins API
  slug: postman-gravitee-plugins-api
- collection_type: postman
  name: Gravitee.io - Access Management alerts Policy API
  slug: postman-gravitee-policy-api
- collection_type: postman
  name: Gravitee.io - Access Management alerts preview API
  slug: postman-gravitee-preview-api
- collection_type: postman
  name: Gravitee.io - Access Management alerts protected-resource API
  slug: postman-gravitee-protected-resource-api
- collection_type: postman
  name: Gravitee.io - Access Management alerts Reporter API
  slug: postman-gravitee-reporter-api
- collection_type: postman
  name: Gravitee.io - Access Management alerts Resource API
  slug: postman-gravitee-resource-api
- collection_type: postman
  name: Gravitee.io - Access Management alerts role API
  slug: postman-gravitee-role-api
- collection_type: postman
  name: Gravitee.io - Access Management alerts scope API
  slug: postman-gravitee-scope-api
- collection_type: postman
  name: Gravitee.io - Access Management alerts sharding-tags API
  slug: postman-gravitee-sharding-tags-api
- collection_type: postman
  name: Gravitee.io - Access Management alerts Subscriptions API
  slug: postman-gravitee-subscriptions-api
- collection_type: postman
  name: Gravitee.io - Access Management alerts theme API
  slug: postman-gravitee-theme-api
- collection_type: postman
  name: Gravitee.io - Access Management alerts UI API
  slug: postman-gravitee-ui-api
- collection_type: postman
  name: Gravitee.io - Access Management alerts user API
  slug: postman-gravitee-user-api
- collection_type: postman
  name: Gravitee.io - Access Management alerts user notifications API
  slug: postman-gravitee-user-notifications-api
- collection_type: postman
  name: Gravitee.io - Access Management alerts Users API
  slug: postman-gravitee-users-api
- collection_type: open
  name: Gravitee.io - Access Management alerts API
  slug: open-gravitee-alerts-api
- collection_type: open
  name: Gravitee.io - Access Management API
  slug: open-gravitee-am
- collection_type: open
  name: Gravitee.io - Access Management alerts Analytics API
  slug: open-gravitee-analytics-api
- collection_type: open
  name: Gravitee.io - Access Management alerts API Products API
  slug: open-gravitee-api-products-api
- collection_type: open
  name: Gravitee.io APIM Management API
  slug: open-gravitee-apim
- collection_type: open
  name: Gravitee.io - Access Management alerts APIs API
  slug: open-gravitee-apis-api
- collection_type: open
  name: Gravitee.io - Access Management alerts application API
  slug: open-gravitee-application-api
- collection_type: open
  name: Gravitee.io - Access Management alerts Applications API
  slug: open-gravitee-applications-api
- collection_type: open
  name: Gravitee.io - Access Management alerts audit API
  slug: open-gravitee-audit-api
- collection_type: open
  name: Gravitee.io - Access Management alerts Authentication Device Notifier API
  slug: open-gravitee-authentication-device-notifier-api
- collection_type: open
  name: Gravitee.io - Access Management alerts Authorization Engine API
  slug: open-gravitee-authorization-engine-api
- collection_type: open
  name: Gravitee.io - Access Management alerts Bot Detection API
  slug: open-gravitee-bot-detection-api
- collection_type: open
  name: Gravitee.io - Access Management alerts Certificate API
  slug: open-gravitee-certificate-api
- collection_type: open
  name: Gravitee.io - Access Management alerts data-sources API
  slug: open-gravitee-data-sources-api
- collection_type: open
  name: Gravitee.io - Access Management alerts dataPlane API
  slug: open-gravitee-dataplane-api
- collection_type: open
  name: Gravitee.io - Access Management alerts Device Identifier API
  slug: open-gravitee-device-identifier-api
- collection_type: open
  name: Gravitee.io - Access Management alerts device identifiers API
  slug: open-gravitee-device-identifiers-api
- collection_type: open
  name: Gravitee.io - Access Management alerts devices API
  slug: open-gravitee-devices-api
- collection_type: open
  name: Gravitee.io - Access Management alerts dictionary API
  slug: open-gravitee-dictionary-api
- collection_type: open
  name: Gravitee.io - Access Management alerts domain API
  slug: open-gravitee-domain-api
- collection_type: open
  name: Gravitee.io - Access Management alerts email API
  slug: open-gravitee-email-api
- collection_type: open
  name: Gravitee.io - Access Management alerts entrypoints API
  slug: open-gravitee-entrypoints-api
- collection_type: open
  name: Gravitee.io - Access Management alerts Extension Grant API
  slug: open-gravitee-extension-grant-api
- collection_type: open
  name: Gravitee.io - Access Management alerts Factor API
  slug: open-gravitee-factor-api
- collection_type: open
  name: Gravitee.io - Access Management alerts flow API
  slug: open-gravitee-flow-api
- collection_type: open
  name: Gravitee.io - Access Management alerts form API
  slug: open-gravitee-form-api
- collection_type: open
  name: Gravitee.io - Access Management alerts group API
  slug: open-gravitee-group-api
- collection_type: open
  name: Gravitee.io - Access Management alerts Identity Provider API
  slug: open-gravitee-identity-provider-api
- collection_type: open
  name: Gravitee.io - Access Management alerts Installation API
  slug: open-gravitee-installation-api
- collection_type: open
  name: Gravitee.io - Access Management alerts Logs API
  slug: open-gravitee-logs-api
- collection_type: open
  name: Gravitee.io - Access Management alerts Newsletter API
  slug: open-gravitee-newsletter-api
- collection_type: open
  name: Gravitee.io - Access Management alerts Notifier API
  slug: open-gravitee-notifier-api
- collection_type: open
  name: Gravitee.io - Access Management alerts Organizations API
  slug: open-gravitee-organizations-api
- collection_type: open
  name: Gravitee.io - Access Management alerts Password Policy API
  slug: open-gravitee-password-policy-api
- collection_type: open
  name: Gravitee.io - Access Management alerts Plans API
  slug: open-gravitee-plans-api
- collection_type: open
  name: Gravitee.io - Access Management alerts platform API
  slug: open-gravitee-platform-api
- collection_type: open
  name: Gravitee.io - Access Management alerts Plugin API
  slug: open-gravitee-plugin-api
- collection_type: open
  name: Gravitee.io - Access Management alerts Plugins API
  slug: open-gravitee-plugins-api
- collection_type: open
  name: Gravitee.io - Access Management alerts Policy API
  slug: open-gravitee-policy-api
- collection_type: open
  name: Gravitee.io - Access Management alerts protected-resource API
  slug: open-gravitee-protected-resource-api
- collection_type: open
  name: Gravitee.io - Access Management alerts Reporter API
  slug: open-gravitee-reporter-api
- collection_type: open
  name: Gravitee.io - Access Management alerts Resource API
  slug: open-gravitee-resource-api
- collection_type: open
  name: Gravitee.io - Access Management alerts role API
  slug: open-gravitee-role-api
- collection_type: open
  name: Gravitee.io - Access Management alerts scope API
  slug: open-gravitee-scope-api
- collection_type: open
  name: Gravitee.io - Access Management alerts sharding-tags API
  slug: open-gravitee-sharding-tags-api
- collection_type: open
  name: Gravitee.io - Access Management alerts Subscriptions API
  slug: open-gravitee-subscriptions-api
- collection_type: open
  name: Gravitee.io - Access Management alerts theme API
  slug: open-gravitee-theme-api
- collection_type: open
  name: Gravitee.io - Access Management alerts UI API
  slug: open-gravitee-ui-api
- collection_type: open
  name: Gravitee.io - Access Management alerts user API
  slug: open-gravitee-user-api
- collection_type: open
  name: Gravitee.io - Access Management alerts user notifications API
  slug: open-gravitee-user-notifications-api
- collection_type: open
  name: Gravitee.io - Access Management alerts Users API
  slug: open-gravitee-users-api
common:
- group: design
  href: https://artifacts.apis.io/gravitee/rules/gravitee-rules.yml
  title: ''
  type: Spectral
  url: rules/gravitee-rules.yml
- group: design
  href: https://artifacts.apis.io/gravitee/rules/gravitee-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/gravitee-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/gravitee/json-ld/gravitee-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/gravitee-context.jsonld
- group: design
  href: https://artifacts.apis.io/gravitee/vocabulary/gravitee-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/gravitee-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/gravitee/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/gravitee/data-model/gravitee-data-model.yml
  title: ''
  type: DataModel
  url: data-model/gravitee-data-model.yml
- group: build
  href: https://artifacts.apis.io/gravitee/cli/gravitee-cli.yml
  title: ''
  type: CLI
  url: cli/gravitee-cli.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.gravitee.io/
- group: design
  href: https://artifacts.apis.io/gravitee/errors/gravitee-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/gravitee-problem-types.yml
- group: design
  href: https://artifacts.apis.io/gravitee/conformance/gravitee-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gravitee-conformance.yml
- group: agent
  href: https://artifacts.apis.io/gravitee/llms/gravitee-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gravitee-llms.txt
- group: auth
  href: https://artifacts.apis.io/gravitee/well-known/gravitee-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/gravitee-www-security.txt
- group: agent
  href: https://artifacts.apis.io/gravitee/well-known/gravitee-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gravitee-well-known.yml
- group: other
  href: https://artifacts.apis.io/gravitee/hosts/gravitee-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gravitee-hosts.yml
- group: other
  href: https://artifacts.apis.io/gravitee/vendors/gravitee-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gravitee-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.gravitee.io/news
- group: docs
  title: ''
  type: APIReference
  url: https://docs.gravitee.io/apim/3.x/apim_installguide_rest_apis_documentation.html
- group: other
  href: https://artifacts.apis.io/gravitee/vendor-facets/gravitee-vendor-facets.yml
  title: ''
  type: VendorFacets
  url: vendor-facets/gravitee-vendor-facets.yml
- group: other
  href: https://artifacts.apis.io/gravitee/capabilities/gravitee-capability-edges.yml
  title: Gravitee Business Capability Map
  type: CapabilityMap
  url: capabilities/gravitee-capability-edges.yml
- group: operate
  title: ''
  type: Releases
  url: https://github.com/gravitee-io/gravitee-cockpit-connectors/releases
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/gravitee-io/gravitee-cockpit-connectors/blob/master/CONTRIBUTING.adoc
- group: other
  title: Ambassador Labs / Emissary-Ingress
  type: Subsidiary
  url: https://www.getambassador.io/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.gravitee.io/privacy-policy
- group: start
  title: ''
  type: Signup
  url: https://eu-auth.cloud.gravitee.io/cloud/register?response_type=code&client_id=fd45d898-e621-4b12-85d8-98e621ab1237&redirect_uri=https%3A%2F%2Feu.cloud.gravitee.io&scope=openid+profile+email+offline_access&createUser=true
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/gravitee/overview
- group: other
  href: https://artifacts.apis.io/gravitee/a2a/gravitee-a2a.yml
  title: A2A Agent Card
  type: AgentCard
  url: a2a/gravitee-a2a.yml
- group: agent
  href: https://artifacts.apis.io/gravitee/agentic-access/gravitee-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/gravitee-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/gravitee/security/gravitee-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/gravitee-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/gravitee/security/gravitee-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gravitee-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/gravitee/authentication/gravitee-authentication.yml
  title: ''
  type: Authentication
  url: authentication/gravitee-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/gravitee-io
- group: company
  title: ''
  type: Website
  url: https://www.gravitee.io/
- group: docs
  title: ''
  type: Documentation
  url: https://documentation.gravitee.io/
- group: start
  title: ''
  type: GettingStarted
  url: https://documentation.gravitee.io/apim/getting-started
- group: company
  title: ''
  type: Blog
  url: https://www.gravitee.io/blog/all
- group: commercial
  title: ''
  type: Pricing
  url: https://www.gravitee.io/pricing
- group: operate
  title: ''
  type: ChangeLog
  url: https://documentation.gravitee.io/apim/release-information/changelog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/gravitee-io
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/gravitee-io/gravitee-api-management
- group: operate
  title: ''
  type: Community
  url: https://community.gravitee.io/
- group: operate
  title: ''
  type: Issue Tracker
  url: https://github.com/gravitee-io/gravitee-api-management/issues
- group: company
  title: ''
  type: Partners
  url: https://www.gravitee.io/partners
- group: commercial
  title: ''
  type: License
  url: https://www.apache.org/licenses/LICENSE-2.0
- group: design
  href: https://artifacts.apis.io/gravitee/json-ld/gravitee-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/gravitee-context.jsonld
- group: docs
  href: https://artifacts.apis.io/gravitee/json-schema/gravitee-api-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/gravitee-api-schema.json
- group: docs
  href: https://artifacts.apis.io/gravitee/json-schema/gravitee-plan-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/gravitee-plan-schema.json
- group: docs
  href: https://artifacts.apis.io/gravitee/json-schema/gravitee-domain-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/gravitee-domain-schema.json
- group: commercial
  href: https://artifacts.apis.io/gravitee/plans/gravitee-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/gravitee-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/gravitee/rate-limits/gravitee-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/gravitee-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/gravitee/finops/gravitee-finops.yml
  title: ''
  type: FinOps
  url: finops/gravitee-finops.yml
- group: agent
  title: MCP Server
  type: MCPServer
  url: https://github.com/gravitee-io/gravitee-apim-mcp-server
- group: commercial
  href: https://artifacts.apis.io/gravitee/terms/gravitee-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/gravitee-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/gravitee/privacy/gravitee-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/gravitee-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/gravitee/data-license/gravitee-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/gravitee-data-license.yml
crds:
- name: gravitee.io apidefinitions
  url: https://artifacts.apis.io/gravitee/crd/gravitee.io_apidefinitions.yaml
- name: gravitee.io apiresources
  url: https://artifacts.apis.io/gravitee/crd/gravitee.io_apiresources.yaml
- name: gravitee.io apiv4definitions
  url: https://artifacts.apis.io/gravitee/crd/gravitee.io_apiv4definitions.yaml
- name: gravitee.io applications
  url: https://artifacts.apis.io/gravitee/crd/gravitee.io_applications.yaml
- name: gravitee.io groups
  url: https://artifacts.apis.io/gravitee/crd/gravitee.io_groups.yaml
- name: gravitee.io kafkaroutes
  url: https://artifacts.apis.io/gravitee/crd/gravitee.io_kafkaroutes.yaml
- name: gravitee.io managementcontexts
  url: https://artifacts.apis.io/gravitee/crd/gravitee.io_managementcontexts.yaml
- name: gravitee.io notifications
  url: https://artifacts.apis.io/gravitee/crd/gravitee.io_notifications.yaml
- name: gravitee.io sharedpolicygroups
  url: https://artifacts.apis.io/gravitee/crd/gravitee.io_sharedpolicygroups.yaml
- name: gravitee.io subscriptions
  url: https://artifacts.apis.io/gravitee/crd/gravitee.io_subscriptions.yaml
created: '2026-03-18'
description: Gravitee.io is an open-source API management platform from GraviteeSource, combining a high-performance API Gateway, full-lifecycle API Management, Access Management (IAM), Cockpit (multi-environment control plane), an Alert Engine, a Kubernetes Operator, and a new AI Agent Management suite with native MCP and LLM-proxy capabilities. The core projects are Apache 2.0 OSS, with an Enterprise commercial offering and a managed Gravitee Cloud SaaS. The platform supports synchronous and asynchronous APIs across REST, GraphQL, WebSocket, gRPC, SSE, Webhooks, Kafka, MQTT, AMQP, and Model Context Protocol (MCP).
examples:
- key_count: 5
  name: Gravitee Am Create Application Example
  slug: gravitee-am-create-application-example
- key_count: 5
  name: Gravitee Am Create Domain Example
  slug: gravitee-am-create-domain-example
- key_count: 5
  name: Gravitee Apim Create Api Example
  slug: gravitee-apim-create-api-example
- key_count: 6
  name: Gravitee Apim Create Plan Example
  slug: gravitee-apim-create-plan-example
- key_count: 3
  name: Gravitee Apim Create Subscription Example
  slug: gravitee-apim-create-subscription-example
- key_count: 14
  name: Gravitee Apim Get Api Example
  slug: gravitee-apim-get-api-example
finops:
- has_sources: true
  method: derived
  name: Gravitee Finops
  primary_unit: instance
  service_category: ''
  slug: gravitee-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
json_schemas:
- name: Gravitee API
  property_count: 16
  slug: gravitee-api
- name: Gravitee Security Domain
  property_count: 10
  slug: gravitee-domain
- name: Gravitee Plan
  property_count: 6
  slug: gravitee-plan
json_structures:
- name: Gravitee Api Structure
  property_count: 18
  slug: gravitee-api-structure
jsonld:
- class_count: 0
  name: Gravitee Context
  property_count: 10
  slug: gravitee-context
layout: provider
mcp_servers:
- description: ''
  name: MCP Server
  slug: mcp-server
modified: '2026-05-21'
name: Gravitee
nav: Providers
network: true
overview: 'Gravitee publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 121 APIs, including Analytics API, API Products API, Application API, and 118 more. Tagged areas include API Gateway, API Management, Identity and Access Management, Identity, and Event-Driven.


  The Gravitee catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Gravitee''s developer surface includes CLI, API reference, signup flow, authentication, documentation, getting-started guide, engineering blog, and 47 more developer resources.'
plans:
- name: Gravitee Plans Pricing
  plan_count: 9
  slug: gravitee-plans-pricing
- name: Gravitee Price Estimates
  plan_count: 0
  slug: gravitee-price-estimates
random_paper: 15
rate_limits:
- limit_count: 5
  name: Gravitee Rate Limits
  slug: gravitee-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Gravitee — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: gravitee-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 50
  extends:
  - spectral:oas
  name: Gravitee API Rules
  rule_count: 9
  severity_counts:
    error: 5
    hint: 1
    info: 0
    warn: 3
  slug: gravitee-rules
score:
  band: exemplar
  composite: 67.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.84
      facet: regulatory
      mean: 15.1
      score: 27.4
      weight: 0.15
    - against: base
      contribution: 0.49
      facet: open_source
      score: 68.4
      weight: 0.1
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 63.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 67.35
  coverage:
    artifact_dirs: 47
    catalog_earned: 86.0
    catalog_earned_first_party: 12.0
    catalog_gap: 29.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.2
  facets:
    access_clarity: 83.0
    contract_governance: 37.9
    contract_quality: 58.7
    developer_ergonomics: 75.0
    discoverability: 80.4
    operational_transparency: 35.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  open_source:
    applies: true
    score: 68.4
  previous_composite: 67.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 60.3
      total: 116
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/gravitee/gravitee-2026-06-20T182344.png
security:
- kind: authentication
  name: Gravitee Authentication
  slug: gravitee-authentication
  summary_line: apiKey/http · 4 schemes
- kind: domain-security
  name: Gravitee Domain Security
  slug: gravitee-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Gravitee Trust Center
  slug: gravitee-trust-center
  summary_line: SOC 2, ISO 27001, PCI DSS, HIPAA, GDPR
skill_count: 3
skills:
- name: gravitee-create-and-publish-plan
  slug: gravitee-create-and-publish-plan
  url: https://artifacts.apis.io/gravitee/skills/gravitee-create-and-publish-plan.md
- name: gravitee-create-application
  slug: gravitee-create-application
  url: https://artifacts.apis.io/gravitee/skills/gravitee-create-application.md
- name: gravitee-manage-api-lifecycle
  slug: gravitee-manage-api-lifecycle
  url: https://artifacts.apis.io/gravitee/skills/gravitee-manage-api-lifecycle.md
slug: gravitee
tags:
- API Gateway
- API Management
- Identity and Access Management
- Identity
- Event-Driven
- Kafka Gateway
- Kafka
- MQTT
- GraphQL
- gRPC
- AI Gateway
- MCP
- A2A
- LLM Proxy
- Multi-Gateway Federation
- Developer Portal
- Open Source
- Apache 2.0
website: https://www.gravitee.io/
---
