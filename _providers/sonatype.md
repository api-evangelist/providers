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
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
- acting_count: 143
  human_in_the_loop: 20
  name: Sonatype Agentic Access
  operation_count: 306
  slug: sonatype-agentic-access
  summary_line: 306 operations · 143 acting · 20 human-in-the-loop
api_count: 2
apis:
- baseURL: https://{iq-server-host}/
  baseurl_source: declared
  description: Use the Advanced Search REST API to perform searches on Lifecycle application scan reports.
  name: Sonatype Advanced Search API
  phrasing_intents:
  - id: searchIndex
    intent: Run an advanced search
    question: How do I search components with advanced search?
  - id: getExportResults
    intent: Export advanced search results to CSV
    question: Can I export my advanced search results to a CSV file?
  - id: createSearchIndexAsync
    intent: Rebuild the advanced search index
    question: How do I rebuild the advanced search index?
  - id: cancelSearchIndexRebuild
    intent: Cancel an in-flight search index rebuild
    question: Can I cancel an advanced search index rebuild that is already in progress?
  phrasing_ops: 4
  slug: sonatype-advanced-search-api
- baseURL: https://{iq-server-host}/
  baseurl_source: declared
  description: Use the Application Categories REST API to manage the application categories or tags assigned to the applications in an organization.
  name: Sonatype Application Categories API
  phrasing_intents:
  - id: getTagsUsedByApplications
    intent: List application categories used by apps
    question: Which application categories are in use across my applications?
  - id: getApplicationApplicableTags
    intent: List categories available to an app
    question: Which application categories can I apply to a specific application?
  - id: getApplicableTagsByApplicationPublicId
    intent: List tags an app can be assigned
    question: Which application categories can I assign to an application?
  - id: getTags
    intent: List application categories in an org
    question: What application categories exist in my organization?
  - id: addTag
    intent: Add an application category
    question: How do I create a new application category?
  - id: updateTag
    intent: Update an application category
    question: How do I rename or recolor an existing application category?
  - id: getApplicableTags
    intent: List application categories available to an org
    question: Which application categories can I tag policies against in my organization?
  - id: getAppliedTags
    intent: List application categories applied to apps
    question: Which application categories are actually applied to my applications?
  phrasing_ops: 10
  slug: sonatype-application-categories-api
- baseURL: https://{iq-server-host}/
  baseurl_source: declared
  description: Use this REST API to retrieve the data from an application composition report, that is generated after an evaluation.
  name: Sonatype Application Report Data API
  phrasing_intents:
  - id: getPolicyViolationDiff
    intent: Compare policy violations between two commits
    question: How do I see what policy violations changed between two Git commits?
  - id: getData
    intent: Get an application report (legacy endpoint)
    question: Is there an older endpoint that still returns an application report by scan ID?
  - id: getDependencyTree
    intent: Get the dependency tree of an application scan
    question: How do I see the dependency tree for a Maven or NPM application?
  - id: getPolicyViolations_1
    intent: Get policy violation data for an application scan
    question: What policy violations did an application evaluation find?
  - id: getRawData
    intent: Get the raw data of an application evaluation
    question: What components, licenses and vulnerabilities did an application evaluation find?
  - id: getMetadata
    intent: Get evaluation metadata for an application scan
    question: What metadata is stored for an application evaluation scan?
  phrasing_ops: 6
  slug: sonatype-application-report-data-api
- baseURL: https://{iq-server-host}/
  baseurl_source: declared
  description: Use this REST API to manage applications. In addition to the primary functions of create, update and delete, you can also move applications from one organization to other.
  name: Sonatype Applications API
  phrasing_intents:
  - id: getApplications
    intent: Look up applications by public ID
    question: How do I look up an application by its public ID?
  - id: addApplication
    intent: Create an application under an organization
    question: How do I add a new application to an organization?
  - id: getApplicationsByOrganizationId
    intent: List applications in an organization
    question: What applications exist under a given organization?
  - id: deleteApplication
    intent: Permanently delete an application
    question: How do I permanently delete an application and its data?
  - id: getApplication
    intent: Get an application's details
    question: How do I fetch the details of one application?
  - id: updateApplication
    intent: Rename or retag an application
    question: Can I rename an application or change its tags?
  - id: moveApplication
    intent: Move an application to another organization
    question: Can I move an application from one organization to another?
  - id: cloneApplication
    intent: Clone an existing application
    question: How do I make a copy of an application?
  phrasing_ops: 8
  slug: sonatype-applications-api
- baseURL: https://{iq-server-host}/
  baseurl_source: declared
  description: Use this REST API to access the IQ Server audit logs.
  name: Sonatype Audit Logs API
  phrasing_intents:
  - id: getAuditLogs
    intent: Get audit events for a date range
    question: Who changed what in IQ or Lifecycle over a date range?
  phrasing_ops: 1
  slug: sonatype-audit-logs-api
- baseURL: https://{iq-server-host}/
  baseurl_source: declared
  description: Use this REST API to create and delete auto policy waiver exclusions.
  name: Sonatype Auto Policy Waiver Exclusions API
  phrasing_intents:
  - id: addAutoPolicyWaiveExclusion
    intent: Exclude a policy violation from an auto waiver
    question: How do I stop an auto policy waiver from applying to a specific policy violation?
  - id: getAutoPolicyWaiverExclusions
    intent: List exclusions on an auto policy waiver
    question: Which policy violations are excluded from an auto policy waiver?
  - id: deleteAutoPolicyWaiverExclusion
    intent: Remove an exclusion from an auto waiver
    question: How do I remove a policy violation exclusion from an auto waiver?
  phrasing_ops: 3
  slug: sonatype-auto-policy-waiver-exclusions-api
- baseURL: https://{iq-server-host}/
  baseurl_source: declared
  description: Use this REST API to create, modify and retrieve auto policy waivers.
  name: Sonatype Auto Policy Waivers API
  phrasing_intents:
  - id: addAutoPolicyWaivers
    intent: Create a batch of auto policy waivers
    question: How do I set up several auto policy waivers for an application at once?
  - id: getApplicableAutoWaivers
    intent: List auto policy waivers that apply to a scope
    question: Which auto policy waivers apply to an application or organization?
  - id: getAutoPolicyWaivers
    intent: List all auto policy waivers for a scope
    question: What auto policy waivers are configured for an application?
  - id: addAutoPolicyWaiver
    intent: Create one auto policy waiver
    question: How do I create a single auto policy waiver for an application?
  - id: getAutoPolicyWaiverStatus
    intent: Check the status of an auto policy waiver
    question: Is the auto policy waiver enabled for an application?
  - id: deleteAutoPolicyWaiver
    intent: Delete an auto policy waiver
    question: How do I remove an auto policy waiver from an application?
  - id: getAutoPolicyWaiver
    intent: Get one auto policy waiver
    question: What are the details of a specific auto policy waiver?
  - id: updateAutoPolicyWaiver
    intent: Update an auto policy waiver
    question: How do I change the threat level on an existing auto policy waiver?
  phrasing_ops: 8
  slug: sonatype-auto-policy-waivers-api
- baseURL: https://{iq-server-host}/
  baseurl_source: declared
  description: Use this REST API to manage CI integration configuration. Configurations can be set at organization or application level and are merged from the organization hierarchy with lower levels taking precede
  name: Sonatype CI Configuration API
  phrasing_intents:
  - id: deleteConfiguration
    intent: Delete CI integration configuration
    question: How do I remove the IQ Elements configuration from an application?
  - id: getConfiguration
    intent: Get CI integration configuration
    question: What CI configuration is set for my application?
  - id: setConfiguration
    intent: Set CI integration configuration
    question: How do I configure IQ Elements scanning for my CI pipeline?
  phrasing_ops: 3
  slug: sonatype-ci-configuration-api
- baseURL: https://{iq-server-host}/
  baseurl_source: declared
  description: Use this REST API to manage components that are developed in-house and are not open-source. Claiming the component stores the identity information for the component hash and avoids triggering the Comp
  name: Sonatype Claim Components API
  phrasing_intents:
  - id: getAll
    intent: List claimed components
    question: Which components have been claimed in IQ?
  - id: set
    intent: Claim a component
    question: How do I claim a component in IQ?
  - id: delete
    intent: Delete a claimed component
    question: How do I remove a claim on a component?
  - id: get
    intent: Get a claimed component
    question: What are the details of a claimed component?
  phrasing_ops: 4
  slug: sonatype-claim-components-api
- baseURL: https://{iq-server-host}/
  baseurl_source: declared
  description: Use this REST API to manage component labels for applications, organizations and repositories. Component Labels can be used as attributes of a component at the time of creating policies. A policy viol
  name: Sonatype Component Labels API
  phrasing_intents:
  - id: getLabels
    intent: Get component labels on an owner
    question: What component labels are assigned to an application or repository?
  - id: addLabel
    intent: Create and assign a component label
    question: How do I add a new component label to an application?
  - id: updateLabel
    intent: Update a component label
    question: How do I change the color or description of an existing component label?
  - id: getApplicableLabels
    intent: List labels applicable to an owner
    question: Which component labels can I assign to this application?
  - id: getApplicableContexts
    intent: See where a label can be applied
    question: In which applications, organizations and repositories can a given label be applied?
  - id: deleteLabel
    intent: Delete a component label
    question: How do I remove a component label from an application?
  phrasing_ops: 6
  slug: sonatype-component-labels-api
- baseURL: https://{iq-server-host}/
  baseurl_source: declared
  description: Use this REST API to search for components in application evaluation reports.
  name: Sonatype Component Search API
  phrasing_intents:
  - id: getCveAffectedComponents
    intent: List applications with components affected by CVEs
    question: Which applications use components that are affected by a given CVE?
  - id: exportComponentSearchReport
    intent: Export CVE-affected components as CSV
    question: How do I download all applications that use components with a CVE as a CSV file?
  - id: searchComponent
    intent: Look up a component by hash, coordinates or package URL
    question: How do I find a component's details using its SHA1 hash?
  phrasing_ops: 3
  slug: sonatype-component-search-api
- baseURL: https://{iq-server-host}/
  baseurl_source: declared
  description: Use this REST API to retrieve a component's security vulnerability data, license data, age and popularity.
  name: Sonatype Components API
  phrasing_intents:
  - id: getComponentDetails
    intent: Look up component details
    question: How do I get detailed info about a component?
  - id: getSuggestedRemediationForComponent
    intent: Get remediation for one component
    question: What remediation does IQ suggest for a single component?
  - id: getComponentVersions
    intent: List known versions of a component
    question: What versions exist for a component?
  - id: deleteComponentLabel
    intent: Remove a label from a component
    question: Can I unlabel a component?
  - id: setComponentLabel
    intent: Label a component
    question: How do I tag a component with a label?
  - id: getSuggestedRemediationForComponents
    intent: Get remediation for many components
    question: Can I get remediation suggestions for a batch of components at once?
  phrasing_ops: 6
  slug: sonatype-components-api
- baseURL: https://{iq-server-host}/
  baseurl_source: declared
  description: 'Use this REST API to access the composite source control management configuration (SCM) for an application or organization. Composite source control configuration is defined as the configuration that '
  name: Sonatype Composite Source Control API
  phrasing_intents:
  - id: getCompositeSourceControlByOwner
    intent: Get an application's composite source control settings
    question: What source control settings are configured for an application?
  phrasing_ops: 1
  slug: sonatype-composite-source-control-api
- baseURL: https://{iq-server-host}/
  baseurl_source: declared
  description: Use this REST API to validate the composite source control management (SCM) configuration. Composite source control configuration is defined as the configuration that is inherited from the parent or i
  name: Sonatype Composite Source Control Validator API
  phrasing_intents:
  - id: validateSourceControlConfig
    intent: Validate a composite source control config
    question: Is the composite source control configuration valid for my application?
  phrasing_ops: 1
  slug: sonatype-composite-source-control-validator-api
- baseURL: https://{iq-server-host}/
  baseurl_source: declared
  description: Use this REST API to manage the configuration of an existing Atlassian Crowd Server that is being used to authenticate users for IQ Server.
  name: Sonatype Config Crowd API
  phrasing_intents:
  - id: deleteCrowdConfiguration
    intent: Remove the Atlassian Crowd configuration
    question: How do I disconnect the Atlassian Crowd server from Nexus Lifecycle?
  - id: getCrowdConfiguration
    intent: Get the Atlassian Crowd configuration
    question: What are the current settings for the Atlassian Crowd server integration?
  - id: insertOrUpdateCrowdConfiguration
    intent: Save or update the Atlassian Crowd configuration
    question: How do I connect Nexus Lifecycle to an Atlassian Crowd server?
  - id: testCrowdConfiguration
    intent: Test the Atlassian Crowd configuration
    question: Can I verify that the Atlassian Crowd server configuration works?
  phrasing_ops: 4
  slug: sonatype-config-crowd-api
- baseURL: https://{iq-server-host}/
  baseurl_source: declared
  description: Use this REST API to manage Jira configurations to receive notifications from Lifecycle. It is supported for Jira Cloud, Jira Server, and Jira Data Center.
  name: Sonatype Config Jira API
  phrasing_intents:
  - id: deleteConfiguration_2
    intent: Delete the Jira configuration
    question: How do I disconnect IQ from Jira?
  - id: getConfiguration_2
    intent: Get the Jira configuration
    question: What Jira server URL and custom fields are configured for IQ?
  - id: setConfiguration_2
    intent: Set the Jira configuration
    question: How do I connect IQ to a Jira server?
  phrasing_ops: 3
  slug: sonatype-config-jira-api
- baseURL: https://{iq-server-host}/
  baseurl_source: declared
  description: Use this REST API to manage the configuration of an SMTP server, to receive email notifications.
  name: Sonatype Config Mail API
  phrasing_intents:
  - id: deleteConfiguration_3
    intent: Disable or remove the SMTP mail configuration
    question: How do I stop sending emails by removing the mail configuration?
  - id: getConfiguration_3
    intent: Get the SMTP mail configuration
    question: What SMTP server settings are currently configured for sending emails?
  - id: setConfiguration_3
    intent: Configure or update the SMTP mail server
    question: How do I set up the SMTP server for sending emails?
  - id: testConfiguration
    intent: Test an SMTP configuration without saving it
    question: Can I send a test email to check the mail configuration works?
  phrasing_ops: 4
  slug: sonatype-config-mail-api
- baseURL: https://{iq-server-host}/
  baseurl_source: declared
  description: Use this REST API to manage the OIDC configuration for IQ Server.
  name: Sonatype Config OIDC API
  phrasing_intents:
  - id: deleteOidcConfiguration
    intent: Remove the OIDC configuration
    question: How do I disable OpenID Connect SSO?
  - id: getOidcConfiguration
    intent: Get the OIDC configuration
    question: What OpenID Connect settings are configured on IQ Server?
  - id: insertOrUpdateOidcConfiguration
    intent: Enable or update OIDC SSO
    question: How do I turn on single sign-on with OpenID Connect?
  phrasing_ops: 3
  slug: sonatype-config-oidc-api
- baseURL: https://{iq-server-host}/
  baseurl_source: declared
  description: Use this REST API to manage the configuration of IQ Server with an existing HTTP proxy server.
  name: Sonatype Config Proxy Server API
  phrasing_intents:
  - id: deleteConfiguration_4
    intent: Delete the HTTP proxy server configuration
    question: How do I remove the HTTP proxy server configuration?
  - id: getConfiguration_4
    intent: Get the HTTP proxy server configuration
    question: What hostname and port is the HTTP proxy server configured with?
  - id: setConfiguration_4
    intent: Set the HTTP proxy server configuration
    question: How do I configure a proxy server for the proxy server?
  phrasing_ops: 3
  slug: sonatype-config-proxy-server-api
- baseURL: https://{iq-server-host}/
  baseurl_source: declared
  description: Use this REST API to manage the configuration of a reverse proxy server.
  name: Sonatype Config Reverse Proxy Authentication API
  phrasing_intents:
  - id: deleteConfiguration_5
    intent: Remove the reverse proxy authentication config
    question: How do I remove the reverse proxy authentication configuration?
  - id: getConfiguration_5
    intent: Get the reverse proxy authentication config
    question: Is reverse proxy authentication enabled in my Lifecycle or IQ server?
  - id: setConfiguration_5
    intent: Configure reverse proxy authentication
    question: How do I turn on reverse proxy authentication for IQ?
  phrasing_ops: 3
  slug: sonatype-config-reverse-proxy-authentication-api
- baseURL: https://{iq-server-host}/
  baseurl_source: declared
  description: Use this REST API to manage the SAML configuration for IQ Server.
  name: Sonatype Config SAML API
  phrasing_intents:
  - id: deleteSamlConfiguration
    intent: Remove the SAML configuration
    question: How do I disable SSO by removing the SAML configuration?
  - id: getSamlConfiguration
    intent: Get the SAML configuration
    question: What SAML configuration is currently set up for SSO?
  - id: insertOrUpdateSamlConfiguration
    intent: Enable SSO with SAML
    question: How do I turn on SSO using my identity provider's SAML metadata?
  - id: getMetadata
    intent: Get the SAML metadata descriptor
    question: Where do I get IQ Server's SAML metadata descriptor?
  phrasing_ops: 4
  slug: sonatype-config-saml-api
- baseURL: https://{iq-server-host}/
  baseurl_source: declared
  description: Use this REST API to manage the configuration of IQ Server with your Source Control Management (SCM) system (e.g. GitHub).
  name: Sonatype Config Source Control API
  phrasing_intents:
  - id: deleteConfiguration_6
    intent: Delete the source control configuration
    question: How do I remove the source control configuration from IQ Server?
  - id: getConfiguration_6
    intent: Get the source control configuration
    question: What source control settings are configured on IQ Server?
  - id: setConfiguration_6
    intent: Set the source control configuration
    question: How do I change the branch monitoring interval for IQ Server?
  phrasing_ops: 3
  slug: sonatype-config-source-control-api
- baseURL: https://{iq-server-host}/
  baseurl_source: declared
  description: Use this REST API to manage the configuration of a Zscaler service.
  name: Sonatype Config Zscaler API
  phrasing_intents:
  - id: deleteConfiguration_7
    intent: Disable or remove the Zscaler server configuration
    question: How do I disable the Zscaler server configuration?
  - id: getConfiguration_8
    intent: Get the Zscaler server configuration
    question: What Zscaler server configuration is currently set up?
  - id: setConfiguration_7
    intent: Configure the Zscaler server
    question: How do I set up a Zscaler server with an API key and username?
  - id: testConfiguration_1
    intent: Test the Zscaler server configuration
    question: Can I test the Zscaler server configuration before saving it?
  - id: deleteAllCategories
    intent: Delete all Zscaler formats
    question: How do I clear every format from my Zscaler instance?
  - id: triggerUpdateAll
    intent: Update all Zscaler formats at once
    question: How do I push all configured formats to my Zscaler instance in one go?
  - id: deleteCategory
    intent: Delete one Zscaler format
    question: How do I remove just the NuGet format from my Zscaler server?
  - id: triggerUpdate
    intent: Update one Zscaler format
    question: How do I update just the Maven format on my Zscaler server?
  phrasing_ops: 9
  slug: sonatype-config-zscaler-api
- baseURL: https://{iq-server-host}/
  baseurl_source: declared
  description: Use this REST API to configure the IQ Server system properties. We strongly recommend using this REST API instead of config.yml for versions 142 and higher.
  name: Sonatype Configuration API
  phrasing_intents:
  - id: deleteConfiguration_1
    intent: Disable IQ Server system properties
    question: How do I disable an IQ Server system property?
  - id: getConfiguration_1
    intent: Get an IQ Server system property
    question: How do I read a configured IQ Server system property?
  - id: setConfiguration_1
    intent: Set IQ Server system properties
    question: How do I change the base URL IQ Server uses for its own URL?
  - id: invalidateCache
    intent: Clear the integration version cache
    question: How do I make IQ Server recognize a new integration version right away?
  phrasing_ops: 4
  slug: sonatype-configuration-api
- baseURL: https://{iq-server-host}/
  baseurl_source: declared
  description: Use this REST API to manage the configuration of Firewall for JFrog Artifactory.
  name: Sonatype Configure Artifactory Connection API
  phrasing_intents:
  - id: getOwnerArtifactoryConnection
    intent: Get an owner's Artifactory connection
    question: What Artifactory connection is configured for a given owner?
  - id: addArtifactoryConnection
    intent: Add an Artifactory connection
    question: How do I connect a new Artifactory server to IQ?
  - id: updateOwnerArtifactoryConnectionStatus
    intent: Enable or disable an owner's Artifactory connection
    question: How do I turn off Artifactory scanning for an owner?
  - id: testArtifactoryConnection
    intent: Test an owner's Artifactory connection
    question: Can I check that an Artifactory connection works before saving it?
  - id: deleteArtifactoryConnection
    intent: Delete an Artifactory connection
    question: How do I remove an Artifactory connection from an owner?
  - id: getArtifactoryConnection
    intent: Get an Artifactory connection
    question: What URL and username does a specific Artifactory connection use?
  - id: updateArtifactoryConnection
    intent: Update an Artifactory connection
    question: How do I change the URL of an existing Artifactory connection?
  - id: testArtifactoryConnection_1
    intent: Test an existing Artifactory connection
    question: Can I verify an Artifactory connection using its connection ID?
  phrasing_ops: 8
  slug: sonatype-configure-artifactory-connection-api
- baseURL: https://{iq-server-host}/
  baseurl_source: declared
  description: Use the CPE Matching Configuration REST API to add/set/remove cpe matching configuration to organizations and applications
  name: Sonatype CPE Matching Configuration API
  phrasing_intents:
  - id: getCpeMatchingConfiguration
    intent: Get the CPE matching configuration
    question: What CPE matching configuration is applied to my organization?
  - id: updateCpeMatchingConfiguration
    intent: Update the CPE matching configuration
    question: How do I turn on CPE matching for an organization?
  phrasing_ops: 2
  slug: sonatype-cpe-matching-configuration-api
- baseURL: https://{iq-server-host}/
  baseurl_source: declared
  description: Use the CycloneDX REST API to generate CycloneDX SBOMs in XML or JSON formats, containing coordinates and licenses for components found in a scan report.
  name: Sonatype CycloneDX API
  phrasing_intents:
  - id: getByReportId
    intent: Get a CycloneDX SBOM for a report
    question: Can I export a CycloneDX SBOM for a specific IQ scan report?
  - id: getLatest
    intent: Get a CycloneDX SBOM for a stage
    question: Can I get the latest CycloneDX SBOM for a development stage?
  phrasing_ops: 2
  slug: sonatype-cyclonedx-api
- baseURL: https://{iq-server-host}/
  baseurl_source: declared
  description: Set policies for automatic purging of obsolete application and Success Metrics reports. <p>Note that IQ Server has a preset limit of purging 5000 reports in one execution of its report purging job.
  name: Sonatype Data Retention Policies API
  phrasing_intents:
  - id: getDataRetentionPolicies
    intent: View an organization's data retention policies
    question: How long does IQ Server keep application reports and success metrics before deleting them?
  - id: setDataRetentionPolicies
    intent: Set an organization's data retention policies
    question: How do I change how long IQ Server keeps application reports?
  - id: getParentDataRetentionPolicies
    intent: View the parent organization's retention policies
    question: What data retention settings does my parent organization use?
  phrasing_ops: 3
  slug: sonatype-data-retention-policies-api
- baseURL: https://{iq-server-host}/
  baseurl_source: declared
  description: Use this REST API to export Sonatype Developer component priorities data, including security reachability data.
  name: Sonatype Developer Priorities API
  phrasing_intents:
  - id: getPriorities
    intent: Get a scan's developer priorities
    question: What are the security priorities for a component scan?
  - id: getPrioritiesExport
    intent: Export a scan's priorities
    question: How do I export the priorities from a component scan?
  phrasing_ops: 2
  slug: sonatype-developer-priorities-api
- baseURL: https://{iq-server-host}/
  baseurl_source: declared
  description: This REST API returns the OpenAPI documentation for the specified IQ Server REST API.
  name: Sonatype Endpoints API
  phrasing_intents:
  - id: getOpenAPI
    intent: Get the OpenAPI spec for an IQ Server API
    question: Where is the OpenAPI documentation for the IQ Server public REST API?
  phrasing_ops: 1
  slug: sonatype-endpoints-api
- baseURL: https://{iq-server-host}/
  baseurl_source: declared
  description: Use this REST API to enable/disable the IQ Server features.
  name: Sonatype Feature Configuration API
  phrasing_intents:
  - id: disableFeature
    intent: Disable an IQ Server feature
    question: How do I turn off a feature in IQ Server?
  - id: enabledFeature
    intent: Enable an IQ Server feature
    question: How do I turn on a feature in IQ Server?
  phrasing_ops: 2
  slug: sonatype-feature-configuration-api
- baseURL: https://{iq-server-host}/
  baseurl_source: declared
  description: Use this REST API for managing and monitoring firewall features, including metrics, repository management, quarantine operations, and namespace confusion prevention.
  name: Sonatype Firewall API
  phrasing_intents:
  - id: getUnquarantineList
    intent: List components auto-released from quarantine
    question: Which components were auto-released from quarantine?
  - id: getQuarantineList
    intent: List quarantined components
    question: Which components are currently quarantined?
  - id: evaluateComponents_1
    intent: Evaluate components for a repository
    question: How do I evaluate components in a repository manager?
  - id: verifyConnectionAndGetApplications
    intent: Verify firewall connection and list applications
    question: Is my firewall connection working and which applications can I access?
  - id: getContainerImagesInQuarantine
    intent: List quarantined container images
    question: Which container images are quarantined?
  - id: getWaivers
    intent: List container image policy waivers
    question: What policy waivers exist for container images?
  - id: deleteContainerImagePolicyWaiver
    intent: Remove a container image policy waiver
    question: Can I remove a policy waiver on a container image?
  - id: addWaiver
    intent: Waive policy violations on a container image
    question: How do I waive a policy violation on a container image?
  phrasing_ops: 29
  slug: sonatype-firewall-api
- baseURL: https://{iq-server-host}/
  baseurl_source: declared
  description: GitHub App configuration operations
  name: Sonatype GitHub App Configuration API
  phrasing_intents:
  - id: generateManifest
    intent: Generate a GitHub App manifest
    question: How do I create a new GitHub App for my organization?
  - id: handleRedirect
    intent: Complete GitHub App registration
    question: What happens after I submit the manifest to GitHub?
  - id: handleInstallationSetup
    intent: Set up a GitHub App installation
    question: How do I finish setting up a GitHub App installation after authorizing?
  - id: deleteGitHubApp
    intent: Delete a GitHub App
    question: How do I remove a GitHub App I registered?
  - id: listGitHubApps
    intent: List GitHub Apps for an owner
    question: Which GitHub Apps are registered at my organization level?
  phrasing_ops: 5
  slug: sonatype-github-app-configuration-api
- baseURL: https://{iq-server-host}/
  baseurl_source: declared
  description: Use this REST API to retrieve license legal metadata in raw or HTML format.
  name: Sonatype License Legal Metadata Report API
  phrasing_intents:
  - id: getLicenseLegalApplicationReport
    intent: Get raw license legal data for an application
    question: What license obligations apply to the components in my application?
  - id: getLicenseLegalApplicationReport_1
    intent: Get license legal data for an application at a scan stage
    question: What license obligations apply to an application at a specific scan stage?
  - id: getLicenseLegalApplicationHTMLReport
    intent: Get an HTML license legal report for an application stage
    question: Can I get an HTML report of license obligations for an application at a scan stage?
  - id: getLicenseLegalCustomApplicationHTMLReport
    intent: Build a custom license legal HTML report for an app
    question: Can I customize the license legal report for one application's components at a given stage?
  - id: getLicenseLegalCustomApplicationHTMLReport_1
    intent: Generate a license legal app stage report from a template
    question: Can I build a license legal HTML report for one app at a stage from a template?
  - id: getLicenseLegalMultiApplicationReportFromActiveUserFilter
    intent: Generate a license legal report for apps I can access
    question: How do I get license legal data for all applications I have permissions on?
  - id: getLicenseLegalMultiApplicationHTMLReport
    intent: Generate a license legal report for all applications
    question: Can I generate a single HTML license legal report covering every application in the portfolio?
  - id: getLicenseLegalCustomMultiApplicationHTMLReport_1
    intent: Generate a license legal HTML report for every app
    question: Can I generate one HTML report covering license legal data for all applications?
  phrasing_ops: 10
  slug: sonatype-license-legal-metadata-report-api
- baseURL: https://{iq-server-host}/
  baseurl_source: declared
  description: Use this REST API to manage and customize templates for the license legal metadata generated in HTML format.
  name: Sonatype License Legal Metadata Template API
  phrasing_intents:
  - id: getAllAttributionReportTemplates
    intent: List license legal metadata templates
    question: Which templates are available for license legal metadata reports?
  - id: saveAttributionReportTemplate
    intent: Create or update a license legal metadata template
    question: How do I add a custom template for license legal metadata reports?
  - id: deleteAttributionReportTemplate
    intent: Delete a license legal metadata template
    question: How do I remove a license legal metadata template?
  - id: getAttributionReportTemplateById
    intent: Get a license legal metadata template
    question: What does a specific license legal metadata template contain?
  phrasing_ops: 4
  slug: sonatype-license-legal-metadata-template-api
- baseURL: https://{iq-server-host}/
  baseurl_source: declared
  description: Use this REST API to manage license overrides for components in your applicationsorganizations and repositories.
  name: Sonatype License Overrides API
  phrasing_intents:
  - id: getAppliedLicenseOverrides
    intent: Get license overrides applied to a component
    question: Which licenses have been overridden for a component in my application?
  - id: addLicenseOverride
    intent: Override licenses on a component
    question: How do I override the licenses detected on a component?
  - id: getAppliedLicenseOverridesForLegalReviewer
    intent: Get license overrides for a legal reviewer
    question: What license overrides are applied to a component from a legal reviewer's view?
  - id: deleteLicenseOverride
    intent: Delete a license override
    question: How do I remove a license override on a component?
  phrasing_ops: 4
  slug: sonatype-license-overrides-api
- baseURL: https://{iq-server-host}/
  baseurl_source: declared
  description: Use this REST API to create new organizations, retrieve, edit or delete existing organizations.
  name: Sonatype Organizations API
  phrasing_intents:
  - id: getOrganizations
    intent: Find organizations by name
    question: Which organizations exist in IQ Elements?
  - id: addOrganization
    intent: Add an organization
    question: How do I add a new organization?
  - id: getOrganizationsByIds
    intent: Get organizations by internal ID
    question: Can I fetch organizations using their internal IDs?
  - id: deleteOrganization
    intent: Delete an organization
    question: How do I delete an organization?
  - id: getOrganization
    intent: Get an organization
    question: How do I see the details of one organization?
  - id: moveOrganization
    intent: Move an organization under another
    question: How do I change an organization's parent?
  phrasing_ops: 6
  slug: sonatype-organizations-api
- baseURL: https://{iq-server-host}/
  baseurl_source: declared
  description: Use this REST API to retrieve details on all existing policies in your instance of Lifecycle.
  name: Sonatype Policies API
  phrasing_intents:
  - id: getPolicies
    intent: List IQ Elements policies
    question: What policies are defined in IQ Elements?
  phrasing_ops: 1
  slug: sonatype-policies-api
- baseURL: https://{iq-server-host}/
  baseurl_source: declared
  description: 'Use this REST API to perform an application policy evaluation. Policy evaluations are executed asynchronously.<p>This is a 2-step process that involves: 1. Requesting a policy evaluation (POST) 2. Che'
  name: Sonatype Policy Evaluation API
  phrasing_intents:
  - id: evaluateComponents
    intent: Start a component policy evaluation
    question: How do I kick off a policy evaluation for the components of an application?
  - id: promoteScan
    intent: Rescan an older scan for a new stage
    question: How do I reuse an old scan's metadata when promoting binaries to a new stage?
  - id: getComponentEvaluation
    intent: Get a component evaluation result
    question: Where do I fetch the outcome of a component evaluation?
  - id: evaluateSourceControl
    intent: Start a source control policy evaluation
    question: How do I evaluate source control for an application?
  - id: getApplicationEvaluationStatus
    intent: Get an application evaluation status
    question: How do I check whether an application evaluation has finished?
  phrasing_ops: 5
  slug: sonatype-policy-evaluation-api
- baseURL: https://{iq-server-host}/
  baseurl_source: declared
  description: Use this REST API to obtain the violation details, violation details across stages (cross stage), violations occurring due to transitive dependencies and all waivers applicable to a violation. Cross-s
  name: Sonatype Policy Violation Details API
  phrasing_intents:
  - id: getPolicyViolations
    intent: List policy violations for a policy
    question: Which policy violations exist for a given policy?
  - id: getCrossStagePolicyViolationByConstituentId
    intent: Get cross-stage policy violations for a constituent
    question: How long did it take to fix a policy violation across stages?
  - id: getCrossStagePolicyViolationById
    intent: Get a cross-stage policy violation
    question: What is the remediation time for a specific cross-stage violation?
  - id: getTransitivePolicyViolationsByOwnerStageComponent
    intent: List transitive policy violations in a stage
    question: Which transitive policy violations exist for a component in a stage?
  - id: getTransitivePolicyViolationsByAppScanComponent
    intent: List transitive policy violations in a scan
    question: Which transitive policy violations were found in a specific scan?
  - id: getApplicableAutoWaiver
    intent: Get the auto waiver for a violation
    question: Is there an auto waiver that applies to a policy violation?
  - id: getApplicableWaiverRequests
    intent: List waiver requests applicable to a violation
    question: Which waiver requests match a policy violation?
  - id: getApplicableWaivers
    intent: List waivers applicable to a violation
    question: Which waivers cover a policy violation?
  phrasing_ops: 9
  slug: sonatype-policy-violation-details-api
- baseURL: https://{iq-server-host}/
  baseurl_source: declared
  description: Use this rest API to fetch available policy waiver reasons
  name: Sonatype Policy Waiver Reasons API
  phrasing_intents:
  - id: getPolicyWaiverReasons
    intent: List reasons for policy waivers
    question: What reasons can I give when waiving a policy violation?
  phrasing_ops: 1
  slug: sonatype-policy-waiver-reasons-api
- baseURL: https://{iq-server-host}/
  baseurl_source: declared
  description: Use this REST API to manage policy waiver requests.
  name: Sonatype Policy Waiver Requests API
  phrasing_intents:
  - id: addPolicyWaiverRequestByPolicyViolationId
    intent: Request a waiver for a policy violation
    question: How do I ask for a waiver on a specific policy violation?
  - id: reviewPolicyWaiverRequest
    intent: Approve or reject a policy waiver request
    question: Can I approve a policy waiver request submitted by a teammate?
  - id: getPolicyWaiverRequest
    intent: Get a policy waiver request
    question: What are the details of one policy waiver request?
  - id: updatePolicyWaiverRequest
    intent: Update a policy waiver request
    question: Can I change the reason on a policy waiver request I already submitted?
  - id: withdrawPolicyWaiverRequest
    intent: Withdraw a pending policy waiver request
    question: Can I cancel a policy waiver request I submitted by mistake?
  - id: getPolicyWaiverRequests
    intent: List policy waiver requests
    question: Which policy waiver requests exist for an application or repository?
  phrasing_ops: 6
  slug: sonatype-policy-waiver-requests-api
- baseURL: https://{iq-server-host}/
  baseurl_source: declared
  description: Use this REST API to create and retrieve policy waivers.
  name: Sonatype Policy Waivers API
  phrasing_intents:
  - id: addWaiverToTransitivePolicyViolationsByOwnerStageComponent
    intent: Waive transitive policy violations at a stage
    question: Can I waive all transitive policy violations for a component at a specific stage?
  - id: getTransitivePolicyWaiversByAppScanComponent
    intent: List transitive waivers for a scan component
    question: Which transitive policy waivers exist for a component in a specific scan?
  - id: addWaiverToTransitivePolicyViolationsByAppScanComponent
    intent: Waive transitive violations for a scan component
    question: Can I waive transitive policy violations detected in a specific scan?
  - id: requestPolicyWaiver
    intent: Request a policy waiver (deprecated)
    question: Can I still trigger a waiver request webhook for a policy violation?
  - id: getPolicyWaivers
    intent: List policy waivers for an owner
    question: What policy waivers exist for an application or organization?
  - id: addBulkPolicyWaivers
    intent: Create policy waivers for several violations
    question: Can I waive many policy violations in one request?
  - id: addPolicyWaiverByPolicyViolationId
    intent: Waive a single policy violation
    question: Can I waive one specific policy violation?
  - id: deletePolicyWaiver
    intent: Delete a policy waiver
    question: Can I remove a policy waiver I created?
  phrasing_ops: 10
  slug: sonatype-policy-waivers-api
- baseURL: https://{iq-server-host}/
  baseurl_source: declared
  description: Use this REST API to manage a product license.
  name: Sonatype Product License API
  phrasing_intents:
  - id: uninstallLicense
    intent: Uninstall the product license
    question: How do I remove a product license?
  - id: installLicense
    intent: Install a product license file
    question: How do I install a new license file for a product?
  phrasing_ops: 2
  slug: sonatype-product-license-api
- baseURL: https://{iq-server-host}/
  baseurl_source: declared
  description: Use this REST API to view application scan reports, generate a list of stale waivers, view existing policy waivers on components, view quarantined components and retrieve additional metrics data.
  name: Sonatype Reports API
  phrasing_intents:
  - id: getAll_1
    intent: List application security reports
    question: Which applications do I have security reports for?
  - id: getByApplicationId
    intent: Get an application's security report
    question: What does IQ report for one specific application?
  - id: getReportHistoryForApplication
    intent: List an application's scan report history
    question: What scan reports has an application had over time?
  - id: getComponentsInQuarantine
    intent: List quarantined repository components
    question: Which components are quarantined in my repositories?
  - id: getComponentsWithWaivers
    intent: List components with policy waivers
    question: Which components have existing waivers?
  - id: getMetrics
    intent: Get policy evaluation metrics
    question: What are my policy evaluation metrics for a time period?
  - id: getStaleWaivers
    intent: List stale policy waivers
    question: Which waivers are stale and could be applied by mistake?
  phrasing_ops: 7
  slug: sonatype-reports-api
- baseURL: https://{iq-server-host}/
  baseurl_source: declared
  description: Use this REST API to manage quarantined components.
  name: Sonatype Repositories API
  phrasing_intents:
  - id: releaseQuarantineWithoutReEval
    intent: Release a quarantined component without re-evaluation
    question: How do I release a quarantined component from IQ without re-evaluating it?
  - id: getQuarantinedByPath
    intent: List quarantined components in a repository
    question: Which components in my repository are quarantined?
  - id: uploadScan
    intent: Upload a policy scan to a repository
    question: How do I upload a policy evaluation scan to a repository?
  phrasing_ops: 3
  slug: sonatype-repositories-api
- baseURL: https://{iq-server-host}/
  baseurl_source: declared
  description: Use this REST API to manage authorizations for users or user groups. You can view existing role assignments and grant or revoke user authorization on organizations, applications and repositories.
  name: Sonatype Role Memberships API
  phrasing_intents:
  - id: getRoleMembershipsGlobalOrRepositoryContainer
    intent: List global or repository role memberships
    question: Who holds the administrator role across the whole organization?
  - id: setBulkRoleMembersGlobalOrRepositoryContainer
    intent: Replace all members of a role globally
    question: How do I replace every member of a role across the organization at once?
  - id: revokeRoleMembershipGlobalOrRepositoryContainer
    intent: Revoke a role from a user or group globally
    question: How do I take a user's role away across the whole organization?
  - id: grantRoleMembershipGlobalOrRepositoryContainer
    intent: Grant a role to a user or group globally
    question: How do I give a user or group a role across the whole organization?
  - id: getBulkRoleMembershipsGlobalOrRepositoryContainer
    intent: List role memberships across the platform
    question: Who holds each role across all organizations?
  - id: getRoleMembershipsApplicationOrOrganization
    intent: List role memberships for an application or organization
    question: Who holds which roles in a specific application or organization?
  - id: setBulkRoleMembersNonGlobal
    intent: Replace the members of a role
    question: How do I replace everyone on a role at once?
  - id: revokeRoleMembershipApplicationOrOrganization
    intent: Revoke a role from a user or group in an app or org
    question: How do I take a user's role away in one application?
  phrasing_ops: 10
  slug: sonatype-role-memberships-api
- baseURL: https://{iq-server-host}/
  baseurl_source: declared
  description: 'Roles provide sets of permissions that grant access to the functionality in the user interface, through integrations, and when using REST APIs. Permissions are granted by assigning users or groups to '
  name: Sonatype Roles API
  phrasing_intents:
  - id: getRoles
    intent: List custom roles
    question: Which custom roles exist in IQ?
  - id: addRole
    intent: Create a custom role
    question: How do I create a new custom role with specific permissions?
  - id: getTemplateForNewRole
    intent: Get a role creation template
    question: What permissions can I assign when creating a role?
  - id: deleteRole
    intent: Delete a custom role
    question: How do I delete a custom role?
  - id: getRoleById
    intent: Get a role's details
    question: What permissions does a specific role have?
  - id: updateRole
    intent: Update a custom role
    question: How do I change the permissions of an existing role?
  phrasing_ops: 6
  slug: sonatype-roles-api
- baseURL: https://{iq-server-host}/
  baseurl_source: declared
  description: Use this REST API to retrieve security vulnerabilities that have been overridden.
  name: Sonatype Security Vulnerability Overrides API
  phrasing_intents:
  - id: getSecurityVulnerabilityOverrides
    intent: List overridden security vulnerabilities
    question: Which security vulnerabilities have been overridden in IQ?
  phrasing_ops: 1
  slug: sonatype-security-vulnerability-overrides-api
- baseURL: https://{iq-server-host}/
  baseurl_source: declared
  description: The Solutions API from Sonatype — 1 operation(s) for solutions.
  name: Sonatype Solutions API
  phrasing_intents:
  - id: getLicensedSolutions
    intent: List licensed solutions
    question: Which solutions am I licensed to use?
  phrasing_ops: 1
  slug: sonatype-solutions-api
- baseURL: https://{iq-server-host}/
  baseurl_source: declared
  description: Use this REST API to:<ul><li>Create, update and delete source control management (SCM) configuration for the root organization, sub-organizations and applications.</li><li>Automatically assign the dev
  name: Sonatype Source Control API
  phrasing_intents:
  - id: deleteUserMappings
    intent: Delete user mappings for an organization
    question: Can I remove the GitHub user mappings from an organization?
  - id: addUserMappings
    intent: Apply GitHub user mappings to Lifecycle
    question: How do I map GitHub users to IQ roles automatically?
  - id: getUserMappingsByOwner
    intent: Get user mappings for an owner
    question: Which GitHub users are mapped to IQ roles for an application?
  - id: automaticRoleAssignment
    intent: Auto-grant a role to a repository's contributors
    question: Can IQ automatically give a role to everyone who contributes to a repository?
  - id: deleteSourceControl
    intent: Delete an owner's source control settings
    question: Can I disconnect IQ from a repository by deleting its source control settings?
  - id: getSourceControl_1
    intent: Get an owner's source control settings
    question: What source control settings are configured for an organization or application?
  - id: addSourceControl
    intent: Create a source control configuration
    question: How do I connect IQ to a GitHub repository for an organization?
  - id: updateSourceControl
    intent: Update an owner's source control settings
    question: How do I change the base branch or close pull requests after a number of days?
  phrasing_ops: 15
  slug: sonatype-source-control-api
- baseURL: https://{iq-server-host}/
  baseurl_source: declared
  description: Use this REST API to view the response times of a source control evaluation.
  name: Sonatype Source Control Metrics API
  phrasing_intents:
  - id: getSourceControl
    intent: Get source control pull request metrics
    question: What are the pull request metrics for a given owner?
  phrasing_ops: 1
  slug: sonatype-source-control-metrics-api
- baseURL: https://{iq-server-host}/
  baseurl_source: declared
  description: Use this REST API to generate SPDX SBOMs in XML or JSON formats.
  name: Sonatype SPDX API
  phrasing_intents:
  - id: getByScanId
    intent: Get an SPDX SBOM for a scan
    question: Can I export an SPDX document for a specific application scan?
  - id: getLatestForStage
    intent: Get an SPDX SBOM for a stage
    question: Can I generate an SPDX document from the latest evaluation at a stage?
  phrasing_ops: 2
  slug: sonatype-spdx-api
- baseURL: https://{iq-server-host}/
  baseurl_source: declared
  description: Use this REST API to scan SBOMs for your applications.
  name: Sonatype Third-Party Analysis API
  phrasing_intents:
  - id: scanComponents
    intent: Scan an SBOM for an application
    question: How do I analyze a CycloneDX or SPDX SBOM for an application?
  - id: getScanStatus
    intent: Check an SBOM scan's status
    question: Has my SBOM evaluation finished?
  phrasing_ops: 2
  slug: sonatype-third-party-analysis-api
- baseURL: https://{iq-server-host}/
  baseurl_source: declared
  description: Use this REST API to manage user token expiration configuration.
  name: Sonatype User Token Configuration API
  phrasing_intents:
  - id: resetConfiguration
    intent: Reset user token settings to defaults
    question: How do I restore the user token configuration to system defaults?
  - id: getConfiguration_7
    intent: Get the user token configuration
    question: What is the current user token configuration?
  - id: updateConfiguration
    intent: Change the user token expiration
    question: How do I make user tokens expire after a different number of days?
  phrasing_ops: 3
  slug: sonatype-user-token-configuration-api
- baseURL: https://{iq-server-host}/
  baseurl_source: declared
  description: Use this REST API to manage user tokens.
  name: Sonatype User Tokens API
  phrasing_intents:
  - id: getUserTokensByCreatedBetweenAndRealmId
    intent: List user tokens created in a date range
    question: Which user tokens were created between two dates?
  - id: deleteCurrentUserToken
    intent: Delete the current user's token
    question: How do I revoke my own user token?
  - id: createUserToken
    intent: Generate a user token for the current user
    question: How do I create a personal API token for myself?
  - id: getCurrentUserTokenCreateTime
    intent: Get when my user token was created
    question: When was my personal user token created?
  - id: getUserTokenExistsForCurrentUser
    intent: Check if I have a user token
    question: Do I already have a user token?
  - id: purgeUserTokens
    intent: Delete all LDAP user tokens
    question: How do I wipe every LDAP user token at once?
  - id: deleteUserTokenByUserCode
    intent: Delete a user token by user code
    question: How do I delete a user token when I only have the user code?
  - id: getUserTokenByUsernameAndRealmId
    intent: Get a user token by username and realm
    question: How do I look up a user token by username?
  phrasing_ops: 8
  slug: sonatype-user-tokens-api
- baseURL: https://{iq-server-host}/
  baseurl_source: declared
  description: Use this REST API to manage users.
  name: Sonatype Users API
  phrasing_intents:
  - id: getAll_2
    intent: List all users
    question: Which users exist in my Nexus IQ realm?
  - id: add
    intent: Create a user
    question: How do I add a new user to Nexus IQ?
  - id: delete_1
    intent: Delete a user
    question: How do I remove a user?
  - id: get_1
    intent: Get a user
    question: What are the details of one user?
  - id: update
    intent: Update a user
    question: How do I change an existing user's email or name?
  phrasing_ops: 5
  slug: sonatype-users-api
- baseURL: https://{iq-server-host}/
  baseurl_source: declared
  description: Use this REST API to retrieve vulnerability details.
  name: Sonatype Vulnerability Details API
  phrasing_intents:
  - id: getSecurityVulnerabilityDetails
    intent: Look up bulk vulnerability details
    question: How do I get detailed security vulnerability data for several CVEs at once?
  - id: getSecurityVulnerabilityDetails_1
    intent: Get one vulnerability's details
    question: What are the details of a single CVE?
  phrasing_ops: 2
  slug: sonatype-vulnerability-details-api
- baseURL: https://{iq-server-host}/
  baseurl_source: declared
  description: Index Analyze status and rebuild/cleanup job control.
  name: Sonatype Advanced Search Index Health API
  phrasing_intents:
  - id: analyze
    intent: Check advanced search index health
    question: Is the advanced search index healthy right now?
  - id: cancelActiveJob
    intent: Cancel the active index job
    question: Can I stop an index job that is still running?
  - id: getActiveJob
    intent: Get the active index job
    question: Is there an index job currently in progress?
  - id: getJob
    intent: Get an index job
    question: Can I look up the status of a specific index job?
  - id: getJobEvents
    intent: Get events for an index job
    question: What happened during an index job?
  - id: startJob
    intent: Start an advanced search index job
    question: How do I rebuild the advanced search index?
  phrasing_ops: 6
  slug: sonatype-advanced-search-index-health-api
- baseURL: https://{iq-server-host}/
  baseurl_source: declared
  description: The Ai - Developer API from Sonatype — 1 operation(s) for ai - developer.
  name: Sonatype Ai - Developer API
  phrasing_intents:
  - id: getOptIn
    intent: Check whether AI Developer is opted in
    question: Is the AI Developer feature currently opted in for my account?
  - id: optIn
    intent: Opt in to AI Developer
    question: How do I opt in to the AI Developer feature?
  phrasing_ops: 2
  slug: sonatype-ai-developer-api
- baseURL: https://{iq-server-host}/
  baseurl_source: declared
  description: The GitHub App API from Sonatype — 4 operation(s) for github app.
  name: Sonatype GitHub App API
  phrasing_intents:
  - id: deleteGitHubApp
    intent: Delete a GitHub App
    question: How do I remove a GitHub App I registered?
  - id: generateManifest
    intent: Generate a manifest for a GitHub App
    question: How do I generate a GitHub App manifest for Lifecycle integration?
  - id: handleRedirect
    intent: Complete GitHub App registration
    question: What happens after I submit the manifest to GitHub?
  - id: listGitHubApps
    intent: List registered GitHub Apps
    question: Which GitHub Apps are registered at my owner level?
  phrasing_ops: 4
  slug: sonatype-github-app-api
- baseURL: https://{iq-server-host}/
  baseurl_source: declared
  description: Use this REST API to list, grant, and revoke legacy status for policy violations of an application.
  name: Sonatype Legacy Violations API
  phrasing_intents:
  - id: grant
    intent: Mark all policy violations as legacy
    question: How do I mark every policy violation of an application as legacy?
  - id: listLegacyViolations
    intent: List legacy policy violations
    question: Which policy violations of an application have legacy status?
  - id: revoke
    intent: Remove legacy status from policy violations
    question: How do I take legacy status off policy violations?
  phrasing_ops: 3
  slug: sonatype-legacy-violations-api
- baseURL: https://{iq-server-host}/
  baseurl_source: declared
  description: Use this REST API to view and update legacy-violation configuration for an application or organization.
  name: Sonatype Legacy Violations Configuration API
  phrasing_intents:
  - id: getConfig
    intent: Get the legacy violations config for an owner
    question: Is legacy violations enabled for an application or organization?
  - id: setConfig
    intent: Update the legacy violations config for an owner
    question: How do I turn legacy violations on or off for an application?
  phrasing_ops: 2
  slug: sonatype-legacy-violations-configuration-api
- baseURL: https://{iq-server-host}/
  baseurl_source: declared
  description: Export policy configurations for organizations, applications, and repositories
  name: Sonatype Policy Export API
  phrasing_intents:
  - id: exportPolicies
    intent: Export policy configuration for an owner
    question: How do I export the policy rules and conditions for an organization?
  phrasing_ops: 1
  slug: sonatype-policy-export-api
- baseURL: https://{iq-server-host}/
  baseurl_source: declared
  description: Use this REST API to retrieve reachability evidence showing call paths to vulnerable methods for a hosted repository component.
  name: Sonatype Reachability Evidence API
  phrasing_intents:
  - id: getReachabilityEvidence_1
    intent: Get call-path evidence for a vulnerability
    question: How do I see the call paths that reach a specific vulnerable method?
  phrasing_ops: 1
  slug: sonatype-reachability-evidence-api
- baseURL: https://{iq-server-host}/
  baseurl_source: declared
  description: Use this REST API to manage Scan Health configuration. This includes settings for failing scans with zero components detected. Configurations can be set at organization or application level and are in
  name: Sonatype Scan Health Configuration API
  phrasing_intents:
  - id: getConfiguration_6
    intent: Get a Scan Health configuration
    question: Is the zero-component scan check enabled for this application?
  - id: saveConfiguration
    intent: Set a Scan Health configuration
    question: How do I make a scan fail when no components are detected?
  - id: deleteConfiguration_6
    intent: Delete a Scan Health configuration
    question: How do I reset an application's Scan Health setting to inherit from its parent?
  phrasing_ops: 3
  slug: sonatype-scan-health-configuration-api
- baseURL: https://{iq-server-host}/
  baseurl_source: declared
  description: Configure when and to whom notifications are sent before waivers expire.
  name: Sonatype Waiver Expiration Notification Config API
  phrasing_intents:
  - id: getConfig_1
    intent: Get a waiver expiration notification config
    question: Who gets notified when a waiver expires for a repository?
  - id: saveConfig
    intent: Set a waiver expiration notification config
    question: How do I notify specific people when a waiver is about to expire?
  phrasing_ops: 2
  slug: sonatype-waiver-expiration-notification-config-api
artifact_total: 144
collections:
- collection_type: open
  name: Sonatype Lifecycle Public REST Advanced Search API
  slug: open-sonatype-advanced-search-api
- collection_type: open
  name: Sonatype Lifecycle Public REST Advanced Search Application Categories API
  slug: open-sonatype-application-categories-api
- collection_type: open
  name: Sonatype Lifecycle Public REST Advanced Search Application Report Data API
  slug: open-sonatype-application-report-data-api
- collection_type: open
  name: Sonatype Lifecycle Public REST Advanced Search Applications API
  slug: open-sonatype-applications-api
- collection_type: open
  name: Sonatype Lifecycle Public REST Advanced Search Audit Logs API
  slug: open-sonatype-audit-logs-api
- collection_type: open
  name: Sonatype Lifecycle Public REST Advanced Search Auto Policy Waiver Exclusions API
  slug: open-sonatype-auto-policy-waiver-exclusions-api
- collection_type: open
  name: Sonatype Lifecycle Public REST Advanced Search Auto Policy Waivers API
  slug: open-sonatype-auto-policy-waivers-api
- collection_type: open
  name: Sonatype Lifecycle Public REST Advanced Search CI Configuration API
  slug: open-sonatype-ci-configuration-api
- collection_type: open
  name: Sonatype Lifecycle Public REST Advanced Search Claim Components API
  slug: open-sonatype-claim-components-api
- collection_type: open
  name: Sonatype Lifecycle Public REST Advanced Search Component Labels API
  slug: open-sonatype-component-labels-api
- collection_type: open
  name: Sonatype Lifecycle Public REST Advanced Search Component Search API
  slug: open-sonatype-component-search-api
- collection_type: open
  name: Sonatype Lifecycle Public REST Advanced Search Components API
  slug: open-sonatype-components-api
- collection_type: open
  name: Sonatype Lifecycle Public REST Advanced Search Composite Source Control API
  slug: open-sonatype-composite-source-control-api
- collection_type: open
  name: Sonatype Lifecycle Public REST Advanced Search Composite Source Control Validator API
  slug: open-sonatype-composite-source-control-validator-api
- collection_type: open
  name: Sonatype Lifecycle Public REST Advanced Search Config Crowd API
  slug: open-sonatype-config-crowd-api
- collection_type: open
  name: Sonatype Lifecycle Public REST Advanced Search Config Jira API
  slug: open-sonatype-config-jira-api
- collection_type: open
  name: Sonatype Lifecycle Public REST Advanced Search Config Mail API
  slug: open-sonatype-config-mail-api
- collection_type: open
  name: Sonatype Lifecycle Public REST Advanced Search Config OIDC API
  slug: open-sonatype-config-oidc-api
- collection_type: open
  name: Sonatype Lifecycle Public REST Advanced Search Config Proxy Server API
  slug: open-sonatype-config-proxy-server-api
- collection_type: open
  name: Sonatype Lifecycle Public REST Advanced Search Config Reverse Proxy Authentication API
  slug: open-sonatype-config-reverse-proxy-authentication-api
- collection_type: open
  name: Sonatype Lifecycle Public REST Advanced Search Config SAML API
  slug: open-sonatype-config-saml-api
- collection_type: open
  name: Sonatype Lifecycle Public REST Advanced Search Config Source Control API
  slug: open-sonatype-config-source-control-api
- collection_type: open
  name: Sonatype Lifecycle Public REST Advanced Search Config Zscaler API
  slug: open-sonatype-config-zscaler-api
- collection_type: open
  name: Sonatype Lifecycle Public REST Advanced Search Configuration API
  slug: open-sonatype-configuration-api
- collection_type: open
  name: Sonatype Lifecycle Public REST Advanced Search Configure Artifactory Connection API
  slug: open-sonatype-configure-artifactory-connection-api
- collection_type: open
  name: Sonatype Lifecycle Public REST Advanced Search CPE Matching Configuration API
  slug: open-sonatype-cpe-matching-configuration-api
- collection_type: open
  name: Sonatype Lifecycle Public REST Advanced Search CycloneDX API
  slug: open-sonatype-cyclonedx-api
- collection_type: open
  name: Sonatype Lifecycle Public REST Advanced Search Data Retention Policies API
  slug: open-sonatype-data-retention-policies-api
- collection_type: open
  name: Sonatype Lifecycle Public REST Advanced Search Developer Priorities API
  slug: open-sonatype-developer-priorities-api
- collection_type: open
  name: Sonatype Lifecycle Public REST Advanced Search Endpoints API
  slug: open-sonatype-endpoints-api
- collection_type: open
  name: Sonatype Lifecycle Public REST Advanced Search Feature Configuration API
  slug: open-sonatype-feature-configuration-api
- collection_type: open
  name: Sonatype Lifecycle Public REST Advanced Search Firewall API
  slug: open-sonatype-firewall-api
- collection_type: open
  name: Sonatype Lifecycle Public REST Advanced Search GitHub App Configuration API
  slug: open-sonatype-github-app-configuration-api
- collection_type: open
  name: Sonatype Lifecycle Public REST Advanced Search License Legal Metadata Report API
  slug: open-sonatype-license-legal-metadata-report-api
- collection_type: open
  name: Sonatype Lifecycle Public REST Advanced Search License Legal Metadata Template API
  slug: open-sonatype-license-legal-metadata-template-api
- collection_type: open
  name: Sonatype Lifecycle Public REST Advanced Search License Overrides API
  slug: open-sonatype-license-overrides-api
- collection_type: open
  name: Sonatype Lifecycle Public REST API
  slug: open-sonatype-lifecycle
- collection_type: open
  name: Sonatype Lifecycle Public REST Advanced Search Organizations API
  slug: open-sonatype-organizations-api
- collection_type: open
  name: Sonatype Lifecycle Public REST Advanced Search Policies API
  slug: open-sonatype-policies-api
- collection_type: open
  name: Sonatype Lifecycle Public REST Advanced Search Policy Evaluation API
  slug: open-sonatype-policy-evaluation-api
- collection_type: open
  name: Sonatype Lifecycle Public REST Advanced Search Policy Violation Details API
  slug: open-sonatype-policy-violation-details-api
- collection_type: open
  name: Sonatype Lifecycle Public REST Advanced Search Policy Waiver Reasons API
  slug: open-sonatype-policy-waiver-reasons-api
- collection_type: open
  name: Sonatype Lifecycle Public REST Advanced Search Policy Waiver Requests API
  slug: open-sonatype-policy-waiver-requests-api
- collection_type: open
  name: Sonatype Lifecycle Public REST Advanced Search Policy Waivers API
  slug: open-sonatype-policy-waivers-api
- collection_type: open
  name: Sonatype Lifecycle Public REST Advanced Search Product License API
  slug: open-sonatype-product-license-api
- collection_type: open
  name: Sonatype Lifecycle Public REST Advanced Search Reports API
  slug: open-sonatype-reports-api
- collection_type: open
  name: Sonatype Lifecycle Public REST Advanced Search Repositories API
  slug: open-sonatype-repositories-api
- collection_type: open
  name: Sonatype Lifecycle Public REST Advanced Search Role Memberships API
  slug: open-sonatype-role-memberships-api
- collection_type: open
  name: Sonatype Lifecycle Public REST Advanced Search Roles API
  slug: open-sonatype-roles-api
- collection_type: open
  name: Sonatype Lifecycle Public REST Advanced Search Security Vulnerability Overrides API
  slug: open-sonatype-security-vulnerability-overrides-api
- collection_type: open
  name: Sonatype Lifecycle Public REST Advanced Search Solutions API
  slug: open-sonatype-solutions-api
- collection_type: open
  name: Sonatype Lifecycle Public REST Advanced Search Source Control API
  slug: open-sonatype-source-control-api
- collection_type: open
  name: Sonatype Lifecycle Public REST Advanced Search Source Control Metrics API
  slug: open-sonatype-source-control-metrics-api
- collection_type: open
  name: Sonatype Lifecycle Public REST Advanced Search SPDX API
  slug: open-sonatype-spdx-api
- collection_type: open
  name: Sonatype Lifecycle Public REST Advanced Search Third-Party Analysis API
  slug: open-sonatype-third-party-analysis-api
- collection_type: open
  name: Sonatype Lifecycle Public REST Advanced Search User Token Configuration API
  slug: open-sonatype-user-token-configuration-api
- collection_type: open
  name: Sonatype Lifecycle Public REST Advanced Search User Tokens API
  slug: open-sonatype-user-tokens-api
- collection_type: open
  name: Sonatype Lifecycle Public REST Advanced Search Users API
  slug: open-sonatype-users-api
- collection_type: open
  name: Sonatype Lifecycle Public REST Advanced Search Vulnerability Details API
  slug: open-sonatype-vulnerability-details-api
common:
- group: commercial
  href: https://artifacts.apis.io/sonatype/finops/sonatype-finops.yml
  title: ''
  type: FinOps
  url: finops/sonatype-finops.yml
- group: design
  href: https://artifacts.apis.io/sonatype/rules/sonatype-rules.yml
  title: ''
  type: Spectral
  url: rules/sonatype-rules.yml
- group: design
  href: https://artifacts.apis.io/sonatype/rules/sonatype-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/sonatype-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/sonatype/json-ld/sonatype-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/sonatype-context.jsonld
- group: design
  href: https://artifacts.apis.io/sonatype/vocabulary/sonatype-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/sonatype-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/sonatype/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/sonatype/data-model/sonatype-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sonatype-data-model.yml
- group: design
  href: https://artifacts.apis.io/sonatype/errors/sonatype-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/sonatype-problem-types.yml
- group: design
  href: https://artifacts.apis.io/sonatype/conformance/sonatype-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sonatype-conformance.yml
- group: agent
  href: https://artifacts.apis.io/sonatype/llms/sonatype-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sonatype-llms.txt
- group: auth
  href: https://artifacts.apis.io/sonatype/well-known/sonatype-status-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sonatype-status-security.txt
- group: auth
  href: https://artifacts.apis.io/sonatype/well-known/sonatype-learn-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sonatype-learn-security.txt
- group: agent
  href: https://artifacts.apis.io/sonatype/well-known/sonatype-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sonatype-well-known.yml
- group: other
  href: https://artifacts.apis.io/sonatype/hosts/sonatype-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sonatype-hosts.yml
- group: other
  href: https://artifacts.apis.io/sonatype/vendors/sonatype-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sonatype-vendors.yml
- group: build
  href: https://artifacts.apis.io/sonatype/packages/sonatype-packages.yml
  title: ''
  type: SDKs
  url: packages/sonatype-packages.yml
- group: build
  href: https://artifacts.apis.io/sonatype/packages/sonatype-packages.yml
  title: ''
  type: Packages
  url: packages/sonatype-packages.yml
- group: operate
  href: https://artifacts.apis.io/sonatype/rate-limits/sonatype-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sonatype-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/sonatype/plans/sonatype-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sonatype-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/sonatype/capabilities/sonatype-capability-edges.yml
  title: Sonatype Business Capability Map
  type: CapabilityMap
  url: capabilities/sonatype-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/sonatype/agentic-access/sonatype-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sonatype-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/sonatype/security/sonatype-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sonatype-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/sonatype/authentication/sonatype-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sonatype-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/sonatype
- group: start
  title: ''
  type: Portal
  url: https://www.sonatype.com/
- group: docs
  title: ''
  type: Documentation
  url: https://help.sonatype.com/
- group: company
  title: ''
  type: Website
  url: https://www.sonatype.com/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/sonatype-nexus-community
- group: company
  title: ''
  type: Blog
  url: https://www.sonatype.com/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://help.sonatype.com/en/sonatype-iq-server-2025-release-notes.html
- group: operate
  title: ''
  type: Support
  url: https://support.sonatype.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.sonatype.com/products/pricing
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.sonatype.com/solutions/software-developers
- group: company
  title: ''
  type: Newsroom
  url: https://www.sonatype.com/newsroom
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sonatype.com/privacy-policy
- group: auth
  title: ''
  type: Security
  url: https://www.sonatype.com/products/integrations?type=25056582729
- group: start
  title: ''
  type: SignUp
  url: https://guide.sonatype.com/register
- group: operate
  title: ''
  type: StatusPage
  url: https://status.sonatype.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.sonatype.com/terms-of-service
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.sonatype.com/
- group: build
  title: ''
  type: Integrations
  url: https://www.sonatype.com/products/integrations
- group: commercial
  href: https://artifacts.apis.io/sonatype/terms/sonatype-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/sonatype-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/sonatype/privacy/sonatype-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sonatype-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/sonatype/compliance/sonatype-compliance.yml
  title: ''
  type: Attestations
  url: compliance/sonatype-compliance.yml
- group: other
  href: https://artifacts.apis.io/sonatype/eligibility/sonatype-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/sonatype-eligibility.yml
created: '2025-02-12'
description: Sonatype provides software supply chain management solutions including Sonatype Lifecycle (IQ Server), Sonatype Repository Firewall, SBOM Manager, and Nexus Repository. The Lifecycle Public REST API provides 188 endpoints for application portfolio management, policy enforcement, vulnerability reporting, component analysis, SBOM generation, source control integration, and software composition analysis across the SDLC.
examples:
- key_count: 3
  name: Sonatype List Applications Example
  slug: sonatype-list-applications-example
- key_count: 3
  name: Sonatype Search Component Example
  slug: sonatype-search-component-example
finops:
- has_sources: true
  method: derived
  name: Sonatype Finops
  primary_unit: subscription
  service_category: ''
  slug: sonatype-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/sonatype.png
json_schemas:
- name: Sonatype Lifecycle Application
  property_count: 6
  slug: sonatype-application
- name: Sonatype Policy Violation
  property_count: 8
  slug: sonatype-policy-violation
json_structures:
- name: Sonatype Application Structure
  property_count: 0
  slug: sonatype-application-structure
jsonld:
- class_count: 2
  name: Sonatype Context
  property_count: 12
  slug: sonatype-context
layout: provider
modified: '2026-05-19'
name: Sonatype
nav: Providers
network: true
overview: 'Sonatype publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 67 APIs, including Advanced Search API, Application Categories API, Application Report Data API, and 64 more. Tagged areas include Software Supply Chain, Security, Vulnerability Management, SBOM, and Software Composition Analysis.


  The Sonatype catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Sonatype''s developer surface includes authentication, developer portal, documentation, GitHub presence, engineering blog, changelog, support, and 38 more developer resources.'
plans:
- name: Sonatype Plans Pricing
  plan_count: 8
  slug: sonatype-plans-pricing
- name: Sonatype Price Estimates
  plan_count: 0
  slug: sonatype-price-estimates
random_paper: 3
rate_limits:
- limit_count: 4
  name: Sonatype Rate Limits
  slug: sonatype-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Sonatype — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: sonatype-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 49
  extends:
  - spectral:oas
  name: Sonatype API Rules
  rule_count: 8
  severity_counts:
    error: 2
    hint: 0
    info: 0
    warn: 6
  slug: sonatype-rules
score:
  band: strong
  composite: 65.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.24
      facet: regulatory
      mean: 15.1
      score: 30.0
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 62.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 65.61
  coverage:
    artifact_dirs: 41
    catalog_earned: 90.0
    catalog_earned_first_party: 24.0
    catalog_gap: 25.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 89.4
    contract_governance: 31.8
    contract_quality: 58.8
    developer_ergonomics: 52.9
    discoverability: 85.7
    operational_transparency: 57.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 65.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 67
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/sonatype/sonatype-2026-06-20T194159.png
security:
- kind: authentication
  name: Sonatype Authentication
  slug: sonatype-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: Sonatype Domain Security
  slug: sonatype-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: sonatype-create-and-retrieve-organization
  slug: sonatype-create-and-retrieve-organization
  url: https://artifacts.apis.io/sonatype/skills/sonatype-create-and-retrieve-organization.md
- name: sonatype-create-application
  slug: sonatype-create-application
  url: https://artifacts.apis.io/sonatype/skills/sonatype-create-application.md
- name: sonatype-user-management
  slug: sonatype-user-management
  url: https://artifacts.apis.io/sonatype/skills/sonatype-user-management.md
slug: sonatype
tags:
- Software Supply Chain
- Security
- Vulnerability Management
- SBOM
- Software Composition Analysis
- DevSecOps
website: https://www.sonatype.com/
---
