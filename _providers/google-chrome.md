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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 43.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 39
  human_in_the_loop: 2
  name: Google Chrome Agentic Access
  operation_count: 101
  slug: google-chrome-agentic-access
  summary_line: 101 operations · 39 acting · 2 human-in-the-loop
api_count: 9
apis:
- description: APIs for building Chrome browser extensions.
  name: Chrome Extensions API
  slug: chrome-extensions-api
- description: Instrument, inspect, debug and profile Chromium, Chrome and other Blink-based browsers.
  name: Chrome DevTools Protocol
  slug: chrome-devtools-protocol
- description: API for publishing and managing extensions in the Chrome Web Store.
  name: Chrome Web Store API
  slug: chrome-web-store-api
- description: Access real-world user experience data for popular websites.
  name: Chrome User Experience Report API
  slug: chrome-user-experience-report-api
- description: API for programmatically viewing and managing Chrome policies assigned to Organizational Units.
  name: Chrome Policy API
  slug: chrome-policy-api
- description: API to cryptographically verify that ChromeOS clients are genuine and conform to corporate policy.
  name: Chrome Verified Access API
  slug: chrome-verified-access-api
- description: API to check URLs against Google lists of unsafe web resources including phishing and malware sites.
  name: Google Safe Browsing API
  slug: google-safe-browsing-api
- description: API to measure web page performance and receive optimization suggestions using Lighthouse and CrUX data.
  name: PageSpeed Insights API
  slug: pagespeed-insights-api
- description: On-device AI APIs powered by Gemini Nano built into Chrome for text generation, summarization, translation, and more.
  name: Chrome Built-in AI APIs
  slug: chrome-built-in-ai-apis
- baseURL: https://verifiedaccess.googleapis.com
  baseurl_source: declared
  description: The Challenge API from Google Chrome — 2 operation(s) for challenge.
  name: Google Chrome Challenge API
  slug: google-chrome-challenge-api
- baseURL: https://chromemanagement.googleapis.com
  baseurl_source: declared
  description: The Operations API from Google Chrome — 3 operation(s) for operations.
  name: Google Chrome Operations API
  slug: google-chrome-operations-api
- baseURL: https://versionhistory.googleapis.com
  baseurl_source: declared
  description: The Platforms API from Google Chrome — 4 operation(s) for platforms.
  name: Google Chrome Platforms API
  slug: google-chrome-platforms-api
- baseURL: https://chromewebstore.googleapis.com
  baseurl_source: declared
  description: The Publishers API from Google Chrome — 8 operation(s) for publishers.
  name: Google Chrome Publishers API
  slug: google-chrome-publishers-api
- baseURL: https://chromeuxreport.googleapis.com
  baseurl_source: declared
  description: The Records API from Google Chrome — 2 operation(s) for records.
  name: Google Chrome Records API
  slug: google-chrome-records-api
- baseURL: https://chromemanagement.googleapis.com/v1
  baseurl_source: declared
  description: Operations for retrieving information about Chrome apps, extensions, and Android apps available to managed devices.
  name: Google Chrome App Details API
  slug: google-chrome-app-details-api
- baseURL: https://chromemanagement.googleapis.com/v1
  baseurl_source: declared
  description: Operations for generating reports about browsers, devices, installed apps, extensions, and app usage within the enterprise.
  name: Google Chrome Reports API
  slug: google-chrome-reports-api
- baseURL: https://chromemanagement.googleapis.com/v1
  baseurl_source: declared
  description: Operations for retrieving telemetry data from managed ChromeOS devices including hardware specs, OS version, CPU, memory, storage, and network information.
  name: Google Chrome Telemetry Devices API
  slug: google-chrome-telemetry-devices-api
- baseURL: https://chromemanagement.googleapis.com/v1
  baseurl_source: declared
  description: Operations for listing telemetry events from managed ChromeOS devices such as USB peripherals, audio, network state changes, and hardware status events.
  name: Google Chrome Telemetry Events API
  slug: google-chrome-telemetry-events-api
- baseURL: https://chromemanagement.googleapis.com/v1
  baseurl_source: declared
  description: Operations for managing telemetry notification configurations that enable push notifications for telemetry events.
  name: Google Chrome Telemetry Notification Configs API
  slug: google-chrome-telemetry-notification-configs-api
- baseURL: https://chromemanagement.googleapis.com/v1
  baseurl_source: declared
  description: Operations for retrieving telemetry information associated with managed users on ChromeOS devices.
  name: Google Chrome Telemetry Users API
  slug: google-chrome-telemetry-users-api
- baseURL: https://chromemanagement.googleapis.com
  baseurl_source: declared
  description: The Customers API from Google Chrome, for customers.
  name: Google Chrome Customers API
  slug: google-chrome-customers-api
- baseURL: https://chromepolicy.googleapis.com
  baseurl_source: declared
  description: The Media API from Google Chrome, for media.
  name: Google Chrome Media API
  slug: google-chrome-media-api
artifact_total: 143
collections:
- collection_type: open
  name: Google Chrome Management App Details API
  slug: open-google-chrome-app-details-api
- collection_type: open
  name: Google Chrome Management API
  slug: open-google-chrome-management-api
- collection_type: open
  name: Google Chrome Management App Details Reports API
  slug: open-google-chrome-reports-api
- collection_type: open
  name: Google Chrome Management App Details Telemetry Devices API
  slug: open-google-chrome-telemetry-devices-api
- collection_type: open
  name: Google Chrome Management App Details Telemetry Events API
  slug: open-google-chrome-telemetry-events-api
- collection_type: open
  name: Google Chrome Management App Details Telemetry Notification Configs API
  slug: open-google-chrome-telemetry-notification-configs-api
- collection_type: open
  name: Google Chrome Management App Details Telemetry Users API
  slug: open-google-chrome-telemetry-users-api
common:
- group: agent
  href: https://artifacts.apis.io/google-chrome/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://support.google.com/
  title: ''
  type: Support
  url: https://support.google.com/?utm_source=about&utm_medium=referral&utm_campaign=footer-link
- group: design
  href: https://artifacts.apis.io/google-chrome/rules/google-chrome-rules.yml
  title: ''
  type: Spectral
  url: rules/google-chrome-rules.yml
- group: design
  href: https://artifacts.apis.io/google-chrome/rules/google-chrome-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/google-chrome-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/google-chrome/vocabulary/google-chrome-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/google-chrome-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/google-chrome/data-model/google-chrome-data-model.yml
  title: ''
  type: DataModel
  url: data-model/google-chrome-data-model.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://developer.chrome.com/release-notes
- group: design
  href: https://artifacts.apis.io/google-chrome/lifecycle/google-chrome-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/google-chrome-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/google-chrome/errors/google-chrome-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/google-chrome-problem-types.yml
- group: design
  href: https://artifacts.apis.io/google-chrome/conformance/google-chrome-conformance.yml
  title: ''
  type: Conformance
  url: conformance/google-chrome-conformance.yml
- group: agent
  href: https://artifacts.apis.io/google-chrome/llms/google-chrome-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/google-chrome-llms.txt
- group: build
  href: https://artifacts.apis.io/google-chrome/mcp/google-chrome-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/google-chrome-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/google-chrome/mcp/google-chrome-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/google-chrome-mcp.yml
- group: agent
  href: https://artifacts.apis.io/google-chrome/well-known/google-chrome-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/google-chrome-well-known.yml
- group: other
  href: https://artifacts.apis.io/google-chrome/hosts/google-chrome-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/google-chrome-hosts.yml
- group: build
  href: https://artifacts.apis.io/google-chrome/integrations/google-chrome-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/google-chrome-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/google-chrome/packages/google-chrome-packages.yml
  title: ''
  type: SDKs
  url: packages/google-chrome-packages.yml
- group: build
  href: https://artifacts.apis.io/google-chrome/packages/google-chrome-packages.yml
  title: ''
  type: Packages
  url: packages/google-chrome-packages.yml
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
  url: https://accounts.google.com/v3/signin/identifier?continue=https://docs.google.com/&emr=1&followup=https://docs.google.com/&osid=1&passive=1209600&flowName=GlifWebSignIn&flowEntry=ServiceLogin&dsh=S-469134422:1794455791301981
- group: auth
  href: https://artifacts.apis.io/google-chrome/security/google-chrome-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/google-chrome-vulnerability-disclosure.yml
- group: other
  href: https://artifacts.apis.io/google-chrome/capabilities/google-chrome-capability-edges.yml
  title: Google Chrome Business Capability Map
  type: X-CapabilityMap
  url: capabilities/google-chrome-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/google-chrome/overview
- group: commercial
  href: https://artifacts.apis.io/google-chrome/plans/google-chrome-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/google-chrome-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/google-chrome/rate-limits/google-chrome-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/google-chrome-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/google-chrome/finops/google-chrome-finops.yml
  title: ''
  type: FinOps
  url: finops/google-chrome-finops.yml
- group: company
  title: ''
  type: Website
  url: https://google.com
- group: commercial
  title: BSD-3-Clause
  type: License
  url: https://github.com/ChromeDevTools/devtools-protocol/blob/master/LICENSE
- group: agent
  href: https://artifacts.apis.io/google-chrome/agentic-access/google-chrome-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/google-chrome-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/google-chrome/security/google-chrome-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/google-chrome-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/google-chrome/authentication/google-chrome-authentication.yml
  title: ''
  type: Authentication
  url: authentication/google-chrome-authentication.yml
- group: auth
  href: https://artifacts.apis.io/google-chrome/scopes/google-chrome-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/google-chrome-scopes.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/showcase/google-chrome
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.chrome.com/
- group: company
  title: ''
  type: Blog
  url: https://developer.chrome.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/GoogleChrome
- group: other
  title: ''
  type: X
  url: https://twitter.com/ChromiumDev
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/c/GoogleChromeDevelopers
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
  type: ReleaseNotes
  url: https://developer.chrome.com/release-notes
- group: operate
  title: ''
  type: ChangeLog
  url: https://developer.chrome.com/new
- group: operate
  title: ''
  type: StatusPage
  url: https://chromestatus.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.chrome.com/origintrials/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.chrome.com/docs/web-platform/origin-trials
- group: operate
  title: ''
  type: StackOverflow
  url: https://stackoverflow.com/questions/tagged/google-chrome-extension
- group: start
  title: ''
  type: Portal
  url: https://chromeenterprise.google/
- group: other
  title: ''
  type: Resources
  url: https://source.chromium.org/chromium
- group: docs
  href: https://artifacts.apis.io/google-chrome/json-schema/google-chrome-extension-manifest-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/google-chrome-extension-manifest-schema.json
- group: design
  href: https://artifacts.apis.io/google-chrome/json-ld/google-chrome-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/google-chrome-context.jsonld
- group: commercial
  href: https://artifacts.apis.io/google-chrome/terms/google-chrome-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/google-chrome-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/google-chrome/privacy/google-chrome-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/google-chrome-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/google-chrome/eligibility/google-chrome-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/google-chrome-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/google-chrome/data-license/google-chrome-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/google-chrome-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/chromedevtools/chrome-devtools-mcp
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/googlechrome/modern-web-guidance
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/googlechrome/modern-web-guidance-src
created: '2024'
description: Google Docs is an online word processing application that allows individuals and businesses to create, edit, and collaborate on documents in real time. It integrates with other Google Workspace tools such as Drive, Gmail, and Chat, and includes AI features like Gemini for drafting and formatting assistance. The service is offered to users of Google Workspace plans, including business and enterprise customers.
features:
- Chrome Extensions Manifest V3 platform
- Chrome DevTools Protocol for browser automation
- Chrome Web Store publishing and management APIs
- Enterprise device and policy management
- Real user experience metrics (CrUX)
- Safe Browsing URL threat detection
- PageSpeed Insights performance analysis
- Built-in AI APIs (Gemini Nano)
- Verified Access for ChromeOS device attestation
finops:
- has_sources: true
  method: generated
  name: Google Chrome Finops
  primary_unit: ''
  service_category: Browser / Developer Tools
  slug: google-chrome-finops
  template: false
image: https://www.google.com/chrome/static/images/chrome-logo.svg
integrations:
- Google Workspace Admin
- Google Cloud
- Puppeteer
- Playwright
- Selenium
- BigQuery
- Lighthouse
- Google Search Console
json_schemas:
- name: AndroidAppInfo
  property_count: 3
  slug: google-chrome-androidappinfo
- name: AudioStatusReport
  property_count: 7
  slug: google-chrome-audiostatusreport
- name: BatteryInfo
  property_count: 6
  slug: google-chrome-batteryinfo
- name: BatteryStatusReport
  property_count: 8
  slug: google-chrome-batterystatusreport
- name: BootPerformanceReport
  property_count: 6
  slug: google-chrome-bootperformancereport
- name: Challenge
  property_count: 1
  slug: google-chrome-challenge
- name: ChromeAppInfo
  property_count: 21
  slug: google-chrome-chromeappinfo
- name: CountChromeBrowsersNeedingAttentionResponse
  property_count: 4
  slug: google-chrome-countchromebrowsersneedingattentionresponse
- name: CountChromeDevicesReachingAutoExpirationDateResponse
  property_count: 1
  slug: google-chrome-countchromedevicesreachingautoexpirationdateresponse
- name: CountChromeDevicesThatNeedOsUpdateResponse
  property_count: 1
  slug: google-chrome-countchromedevicesthatneedosupdateresponse
- name: CountChromeHardwareFleetDevicesResponse
  property_count: 4
  slug: google-chrome-countchromehardwarefleetdevicesresponse
- name: CountChromeVersionsResponse
  property_count: 3
  slug: google-chrome-countchromeversionsresponse
- name: CountInstalledAppsResponse
  property_count: 3
  slug: google-chrome-countinstalledappsresponse
- name: CpuInfo
  property_count: 5
  slug: google-chrome-cpuinfo
- name: CpuStatusReport
  property_count: 4
  slug: google-chrome-cpustatusreport
- name: Empty
  property_count: 0
  slug: google-chrome-empty
- name: Chrome Extension Manifest (Manifest V3)
  property_count: 41
  slug: google-chrome-extension-manifest
- name: FetchItemStatusResponse
  property_count: 8
  slug: google-chrome-fetch-item-status-response
- name: FindInstalledAppDevicesResponse
  property_count: 3
  slug: google-chrome-findinstalledappdevicesresponse
- name: GoogleChromeManagementV1AppDetails
  property_count: 20
  slug: google-chrome-google-chrome-management-v1-app-details
- name: GoogleChromeManagementV1TelemetryDevice
  property_count: 28
  slug: google-chrome-google-chrome-management-v1-telemetry-device
- name: GoogleChromeManagementVersionsV1CertificateProvisioningProcess
  property_count: 15
  slug: google-chrome-google-chrome-management-versions-v1-certificate-provisioning-process
- name: GoogleChromeManagementVersionsV1ChromeBrowserProfile
  property_count: 27
  slug: google-chrome-google-chrome-management-versions-v1-chrome-browser-profile
- name: GoogleChromeManagementVersionsV1ChromeBrowser
  property_count: 29
  slug: google-chrome-google-chrome-management-versions-v1-chrome-browser
- name: GoogleChromeManagementVersionsV1EnrollmentToken
  property_count: 11
  slug: google-chrome-google-chrome-management-versions-v1-enrollment-token
- name: GoogleChromePolicyVersionsV1BatchInheritOrgUnitPoliciesRequest
  property_count: 1
  slug: google-chrome-google-chrome-policy-versions-v1-batch-inherit-org-unit-policies-request
- name: GoogleChromePolicyVersionsV1BatchModifyOrgUnitPoliciesRequest
  property_count: 1
  slug: google-chrome-google-chrome-policy-versions-v1-batch-modify-org-unit-policies-request
- name: GoogleChromePolicyVersionsV1DefineCertificateRequest
  property_count: 4
  slug: google-chrome-google-chrome-policy-versions-v1-define-certificate-request
- name: GoogleChromePolicyVersionsV1ListGroupPriorityOrderingResponse
  property_count: 4
  slug: google-chrome-google-chrome-policy-versions-v1-list-group-priority-ordering-response
- name: GoogleChromePolicyVersionsV1PolicySchema
  property_count: 13
  slug: google-chrome-google-chrome-policy-versions-v1-policy-schema
- name: GoogleChromePolicyVersionsV1ResolveRequest
  property_count: 4
  slug: google-chrome-google-chrome-policy-versions-v1-resolve-request
- name: GoogleChromePolicyVersionsV1UploadPolicyFileRequest
  property_count: 1
  slug: google-chrome-google-chrome-policy-versions-v1-upload-policy-file-request
- name: GoogleChromePolicyVersionsV1UploadPolicyFileResponse
  property_count: 1
  slug: google-chrome-google-chrome-policy-versions-v1-upload-policy-file-response
- name: GoogleLongrunningCancelOperationRequest
  property_count: 0
  slug: google-chrome-google-longrunning-cancel-operation-request
- name: GoogleLongrunningListOperationsResponse
  property_count: 3
  slug: google-chrome-google-longrunning-list-operations-response
- name: GoogleProtobufEmpty
  property_count: 0
  slug: google-chrome-google-protobuf-empty
- name: GoogleRpcStatus
  property_count: 3
  slug: google-chrome-googlerpcstatus
- name: GraphicsInfo
  property_count: 2
  slug: google-chrome-graphicsinfo
- name: GraphicsStatusReport
  property_count: 2
  slug: google-chrome-graphicsstatusreport
- name: HeartbeatStatusReport
  property_count: 2
  slug: google-chrome-heartbeatstatusreport
- name: ListChannelsResponse
  property_count: 2
  slug: google-chrome-list-channels-response
- name: ListPlatformsResponse
  property_count: 2
  slug: google-chrome-list-platforms-response
- name: ListReleasesResponse
  property_count: 2
  slug: google-chrome-list-releases-response
- name: ListVersionsResponse
  property_count: 2
  slug: google-chrome-list-versions-response
- name: ListTelemetryDevicesResponse
  property_count: 2
  slug: google-chrome-listtelemetrydevicesresponse
- name: ListTelemetryEventsResponse
  property_count: 2
  slug: google-chrome-listtelemetryeventsresponse
- name: ListTelemetryNotificationConfigsResponse
  property_count: 2
  slug: google-chrome-listtelemetrynotificationconfigsresponse
- name: ListTelemetryUsersResponse
  property_count: 2
  slug: google-chrome-listtelemetryusersresponse
- name: MemoryInfo
  property_count: 3
  slug: google-chrome-memoryinfo
- name: MemoryStatusReport
  property_count: 4
  slug: google-chrome-memorystatusreport
- name: NetworkDiagnosticsReport
  property_count: 2
  slug: google-chrome-networkdiagnosticsreport
- name: NetworkInfo
  property_count: 1
  slug: google-chrome-networkinfo
- name: NetworkStatusReport
  property_count: 11
  slug: google-chrome-networkstatusreport
- name: OsUpdateStatus
  property_count: 6
  slug: google-chrome-osupdatestatus
- name: PeripheralsReport
  property_count: 2
  slug: google-chrome-peripheralsreport
- name: PublishItemRequest
  property_count: 4
  slug: google-chrome-publish-item-request
- name: PublishItemResponse
  property_count: 4
  slug: google-chrome-publish-item-response
- name: QueryHistoryRequest
  property_count: 5
  slug: google-chrome-query-history-request
- name: QueryHistoryResponse
  property_count: 2
  slug: google-chrome-query-history-response
- name: QueryItemMetricsResponse
  property_count: 2
  slug: google-chrome-query-item-metrics-response
- name: QueryRequest
  property_count: 5
  slug: google-chrome-query-request
- name: QueryResponse
  property_count: 2
  slug: google-chrome-query-response
- name: RatingSummary
  property_count: 9
  slug: google-chrome-rating-summary
- name: RollbackItemRequest
  property_count: 4
  slug: google-chrome-rollback-item-request
- name: StorageInfo
  property_count: 3
  slug: google-chrome-storageinfo
- name: StorageStatusReport
  property_count: 2
  slug: google-chrome-storagestatusreport
- name: TelemetryDevice
  property_count: 23
  slug: google-chrome-telemetrydevice
- name: TelemetryEvent
  property_count: 9
  slug: google-chrome-telemetryevent
- name: TelemetryNotificationConfig
  property_count: 4
  slug: google-chrome-telemetrynotificationconfig
- name: TelemetryUser
  property_count: 6
  slug: google-chrome-telemetryuser
- name: UploadItemPackageRequest
  property_count: 0
  slug: google-chrome-upload-item-package-request
- name: UploadItemPackageResponse
  property_count: 4
  slug: google-chrome-upload-item-package-response
- name: VerifyChallengeResponseRequest
  property_count: 2
  slug: google-chrome-verify-challenge-response-request
- name: VerifyChallengeResponseResult
  property_count: 13
  slug: google-chrome-verify-challenge-response-result
- name: WebAppInfo
  property_count: 2
  slug: google-chrome-webappinfo
json_structures:
- name: Google Chrome Structure
  property_count: 0
  slug: google-chrome-structure
jsonld:
- class_count: 7
  name: Google Chrome Context
  property_count: 19
  slug: google-chrome-context
layout: provider
mcp_servers:
- description: Official MCP server from the Chrome DevTools team that lets coding agents control and inspect a live Chrome browser (automation, network, performance traces, heap snapshots, Lighthouse).
  name: Chrome DevTools MCP
  slug: chrome-devtools-mcp
modified: '2026-09-16'
name: Google Chrome
nav: Providers
network: true
overview: 'Google Chrome publishes 9 API contracts, indexed on the [APIs.io](https://apis.io/) network as 22 APIs, including Challenge API, Operations API, Platforms API, and 19 more. Tagged areas include Browser, Chrome Extensions, Developer Tools, Web Platform, and Document Editing.


  The Google Chrome catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Google Chrome''s developer surface includes support, sandbox, authentication, engineering blog, YouTube channel, release notes, changelog, and 51 more developer resources.'
plans:
- name: Google Chrome Plans Pricing
  plan_count: 4
  slug: google-chrome-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 7
  name: Google Chrome Rate Limits
  slug: google-chrome-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Google Chrome — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: google-chrome-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 112
  extends:
  - spectral:oas
  name: Google Chrome API Rules
  rule_count: 71
  severity_counts:
    error: 58
    hint: 0
    info: 4
    warn: 9
  slug: google-chrome-rules
scopes:
- name: Google Chrome Scopes
  scope_count: 3
  slug: google-chrome-scopes
  summary_line: 3 scopes · authorizationCode
score:
  band: strong
  composite: 56.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.93
      facet: regulatory
      mean: 15.1
      score: 41.3
      weight: 0.15
    - against: base
      contribution: -5.93
      facet: open_source
      score: 0.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 59.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.59
  coverage:
    artifact_dirs: 46
    catalog_earned: 61.8
    catalog_earned_first_party: 0.0
    catalog_gap: 53.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.3
  facets:
    access_clarity: 46.8
    contract_governance: 22.0
    contract_quality: 80.0
    developer_ergonomics: 72.7
    discoverability: 53.3
    operational_transparency: 57.1
  open_source:
    applies: true
    score: 0.0
  previous_composite: 56.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 53.8
      total: 13
    mcp: first-party
    skills: derived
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
    score: 0.0
screenshot: https://apis.io/screenshots/google-chrome/google-chrome-2026-06-20T182034.png
security:
- kind: authentication
  name: Google Chrome Authentication
  slug: google-chrome-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Google Chrome Domain Security
  slug: google-chrome-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Google Chrome Vulnerability Disclosure
  slug: google-chrome-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: google-chrome-count-chrome-usage
  slug: google-chrome-count-chrome-usage
  url: https://artifacts.apis.io/google-chrome/skills/google-chrome-count-chrome-usage.md
- name: google-chrome-query-records
  slug: google-chrome-query-records
  url: https://artifacts.apis.io/google-chrome/skills/google-chrome-query-records.md
slug: google-chrome
tags:
- Browser
- Chrome Extensions
- Developer Tools
- Web Platform
- Document Editing
- Collaboration
- Cloud Storage
- Productivity
use_cases:
- Building and publishing Chrome browser extensions
- Automating browser testing and debugging
- Managing Chrome enterprise deployments at scale
- Monitoring web performance with real user metrics
- Protecting users from phishing and malware URLs
- Running on-device AI inference in the browser
- Enforcing Chrome policies across organizational units
website: https://google.com
---
