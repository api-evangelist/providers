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
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
    consent_identity: false
    delegated_identity: false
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
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 76
  human_in_the_loop: 6
  name: Opkey Agentic Access
  operation_count: 90
  slug: opkey-agentic-access
  summary_line: 90 operations · 76 acting · 6 human-in-the-loop
api_count: 1
apis:
- description: The official pCloudy MCP server, published by pCloudy as the Python package pcloudy-mcp and run over stdio with uvx. It exposes 36 tools across four groups — device booking, browser booking, app manag
  name: pCloudy MCP Server
  slug: pcloudy-mcp
- baseURL: https://device.pcloudy.com
  baseurl_source: declared
  description: The Apk Instrumentation API from Opkey — 3 operation(s) for apk instrumentation.
  name: Opkey Apk Instrumentation API
  phrasing_intents:
  - id: instrumentInitiate
    intent: Start instrumenting an Android APK
    question: How do I enable test hooks on an Android app before testing it?
  - id: instrumentationProgress
    intent: Check APK instrumentation progress
    question: Has my instrumented APK finished processing?
  - id: downloadInstrumentedFile
    intent: Download an instrumented APK to the cloud drive
    question: Where do I get the instrumented APK once instrumentation is done?
  phrasing_ops: 3
  slug: opkey-apk-instrumentation-api
- baseURL: https://device.pcloudy.com
  baseurl_source: declared
  description: The Apk Instrumentation Apis API from Opkey — 3 operation(s) for apk instrumentation apis.
  name: Opkey Apk Instrumentation Apis API
  phrasing_intents:
  - id: instrumentInitiateLegacy
    intent: Start instrumentation on an APK
    question: How do I start instrumentation on an APK before testing it?
  - id: instrumentationProgressLegacy
    intent: Check APK instrumentation progress
    question: Has my instrumented APK finished processing?
  - id: downloadInstrumented
    intent: Download an instrumented APK
    question: Where do I download the instrumented APK after processing?
  phrasing_ops: 3
  slug: opkey-apk-instrumentation-apis-api
- baseURL: https://device.pcloudy.com
  baseurl_source: declared
  description: The App Center Api API from Opkey — 5 operation(s) for app center api.
  name: Opkey App Center Api
  phrasing_intents:
  - id: getAppCenterApps
    intent: List apps in my App Center account
    question: Which apps are already in my App Center account?
  - id: appCenterReleases
    intent: List builds of an App Center app
    question: What builds of my App Center app are available to install?
  - id: appCenterReleaseDetails
    intent: Get details of one App Center release
    question: What are the details of a specific build of my App Center app?
  - id: downloadUploadAppCenter
    intent: Download or upload an App Center app
    question: How do I install an app from my App Center account on a pCloudy device?
  - id: deleteAppCenterApp
    intent: Delete an App Center app from pCloudy
    question: How do I remove an app I uploaded from App Center?
  phrasing_ops: 5
  slug: opkey-app-center-api-api
- baseURL: https://device.pcloudy.com
  baseurl_source: declared
  description: The App Control API from Opkey — 4 operation(s) for app control.
  name: Opkey App Control API
  phrasing_intents:
  - id: checkAppInstalled
    intent: Check if an app is installed on a device
    question: Is my app already installed on the device before I install it?
  - id: installApp
    intent: Install an app build on a device
    question: How do I install an app build onto a reserved device?
  - id: openApp
    intent: Launch an app on a device
    question: How do I launch an app on a reserved device?
  - id: closeApp
    intent: Close an app on a device
    question: How do I close an app on a device without killing it?
  phrasing_ops: 4
  slug: opkey-app-control-api
- baseURL: https://device.pcloudy.com
  baseurl_source: declared
  description: The Appium Automation API from Opkey — 11 operation(s) for appium automation.
  name: Opkey Appium Automation API
  phrasing_intents:
  - id: lonelyappium
    intent: Keep an Appium session alive on a device
    question: How do I keep an Appium session alive on a device while my external script runs?
  - id: bookDevicesAppium
    intent: Reserve a real device for Appium
    question: Can I book a real device for an Appium test session before I start?
  - id: initAppiumhub
    intent: Start Appium on a device for an uploaded app
    question: How do I start Appium on a device for an app I already uploaded?
  - id: getAppiumFileList
    intent: List performance files for an Appium session
    question: Which performance files are available for an Appium session?
  - id: updateAppiumSession
    intent: Release an Appium device after a set time
    question: How do I make an Appium device release itself after a certain number of minutes?
  - id: downloadAppiumPerf
    intent: Download Appium performance data
    question: How do I download CPU, memory, battery and video performance data from an Appium session?
  - id: appiumSession
    intent: Create an Appium session on a real device
    question: How do I create a new Appium WebDriver session on a pCloudy real device?
  - id: bookDevicesAppiumLegacy
    intent: Book Appium devices for a legacy session
    question: How do I book Android or iOS devices for Appium execution in the legacy way?
  phrasing_ops: 11
  slug: opkey-appium-automation-api
- baseURL: https://device.pcloudy.com
  baseurl_source: declared
  description: The Authentication API from Opkey — 1 operation(s) for authentication.
  name: Opkey Authentication API
  phrasing_intents:
  - id: authentication
    intent: Get an access token for the API
    question: How do I get an access token to call the pCloudy API?
  phrasing_ops: 1
  slug: opkey-authentication-api
- baseURL: https://device.pcloudy.com
  baseurl_source: declared
  description: The Device Booking & Session API from Opkey — 3 operation(s) for device booking & session.
  name: Opkey Device Booking & Session API
  phrasing_intents:
  - id: cleanDevice
    intent: Clean a reserved device
    question: How do I clear leftover app data from a device between test runs?
  - id: releaseDevice
    intent: Release a reserved device
    question: How do I end a device session and return the device to the pool?
  - id: startDeviceServices
    intent: Start device services for a booked session
    question: How do I make a booked device ready for automation commands?
  phrasing_ops: 3
  slug: opkey-device-booking-session-api
- baseURL: https://device.pcloudy.com
  baseurl_source: declared
  description: The Device Interaction API from Opkey — 8 operation(s) for device interaction.
  name: Opkey Device Interaction API
  phrasing_intents:
  - id: sendText
    intent: Type text into the device's input field
    question: How do I type text into a form field on a booked device?
  - id: rotateDevice
    intent: Rotate the device screen
    question: How do I turn a device's screen from portrait to landscape?
  - id: sendHome
    intent: Send the device to its home screen
    question: How do I return an app to the home screen without closing it?
  - id: executeAdb
    intent: Run an Android shell command on a device
    question: How do I run an ADB shell command on a reserved Android device?
  - id: setPasscodeIos
    intent: Set or reset a passcode on an iOS device
    question: How do I lock an iOS device with a passcode for testing?
  - id: toggleOfflineModeEnable
    intent: Enable or disable airplane mode on an iOS device
    question: How do I turn airplane mode on to test offline behaviour?
  - id: biometricAuthentication
    intent: Simulate a biometric unlock on the device
    question: How do I test a biometric-protected login without touching the device?
  - id: injectImage
    intent: Inject an image into the device's camera feed
    question: How do I make an app read a specific image as if it were taken with the camera?
  phrasing_ops: 8
  slug: opkey-device-interaction-api
- baseURL: https://device.pcloudy.com
  baseurl_source: declared
  description: The File Management API from Opkey — 2 operation(s) for file management.
  name: Opkey File Management API
  phrasing_intents:
  - id: filesInfo
    intent: List files and apps in the pCloudy drive
    question: Which apps and data files are available in my pCloudy drive?
  - id: uploadApplication
    intent: Upload an app binary to the pCloudy drive
    question: How do I upload an APK or IPA so it can be installed on pCloudy devices?
  phrasing_ops: 2
  slug: opkey-file-management-api
- baseURL: https://device.pcloudy.com
  baseurl_source: declared
  description: The Generic API from Opkey — 30 operation(s) for generic.
  name: Opkey Generic API
  phrasing_intents:
  - id: killApp
    intent: Force-stop an app on a reserved device
    question: How do I kill a hung Android app on a device I've reserved?
  - id: uninstallApp
    intent: Uninstall an app from a reserved device
    question: How do I remove an app from a device I'm testing on?
  - id: geoIpLocation
    intent: Route a device's traffic through a country
    question: How do I make a device appear to be in another country for geo-targeted testing?
  - id: startStreamer
    intent: Start the live screen stream of a reserved device
    question: How do I start viewing a device's screen in real time?
  - id: setLocation
    intent: Set a mock GPS location on a device
    question: How do I test a map app by placing the device at a specific latitude and longitude?
  - id: setTimezone
    intent: Set a device's time zone
    question: How do I test how an app handles a specific time zone?
  - id: startPerformance
    intent: Start collecting performance data for an app
    question: How do I start gathering CPU, memory and battery usage for an app under test?
  - id: performanceFileList
    intent: List performance data files for a device
    question: Which performance data files are stored for a particular device?
  phrasing_ops: 30
  slug: opkey-generic-api
- baseURL: https://device.pcloudy.com
  baseurl_source: declared
  description: The Network Simulation API from Opkey — 5 operation(s) for network simulation.
  name: Opkey Network Simulation API
  phrasing_intents:
  - id: startNetworkSimulation
    intent: Throttle a device's network
    question: How do I emulate 3G on a booked device?
  - id: stopNetworkSimulation
    intent: Stop network shaping on a device
    question: How do I restore full speed on a device after throttling?
  - id: getNetworkProfiles
    intent: List network profiles available for shaping
    question: Which network profiles like 3G or 4G can I shape a device with?
  - id: setNetworkProfile
    intent: Apply a named network profile to a device
    question: Can I apply a named profile like 4G to a booked device?
  - id: unshapeNetwork
    intent: Remove network shaping from a device
    question: How do I undo the network profile I just applied?
  phrasing_ops: 5
  slug: opkey-network-simulation-api
- baseURL: https://device.pcloudy.com
  baseurl_source: declared
  description: The Performance API from Opkey — 1 operation(s) for performance.
  name: Opkey Performance API
  phrasing_intents:
  - id: startTransaction
    intent: Start a performance transaction on a device
    question: How do I start measuring performance for a user flow on a booked device?
  phrasing_ops: 1
  slug: opkey-performance-api
- baseURL: https://device.pcloudy.com
  baseurl_source: declared
  description: The Resigning Apis API from Opkey — 3 operation(s) for resigning apis.
  name: Opkey Resigning Apis API
  phrasing_intents:
  - id: initiateResigning
    intent: Start resigning an app archive
    question: How do I kick off the resigning of an IPA or APK for a test device?
  - id: resigningProgress
    intent: Check resigning status
    question: Has my resigned archive finished processing?
  - id: downloadResigned
    intent: Download the resigned archive
    question: Where do I download the resigned IPA or APK?
  phrasing_ops: 3
  slug: opkey-resigning-apis-api
- baseURL: https://device.pcloudy.com
  baseurl_source: declared
  description: The Session Media & Logs API from Opkey — 5 operation(s) for session media & logs.
  name: Opkey Session Media & Logs API
  phrasing_intents:
  - id: downloadSessionVideo
    intent: Download a session's screen-recording video
    question: How do I get a shareable link to the screen recording of a recorded session?
  - id: deviceLogsDownload
    intent: Download device logs from a session
    question: Where do I get the logcat or syslog output from a session?
  - id: enableVideoRecord
    intent: Start or stop screen-video recording
    question: How do I start recording the screen during a session?
  - id: crashLogsDownload
    intent: Download iOS crash reports from a session
    question: How do I get the crash reports from an iOS device session?
  - id: videoUploadProgress
    intent: Check a session video upload progress
    question: Has the screen recording video finished uploading yet?
  phrasing_ops: 5
  slug: opkey-session-media-logs-api
- baseURL: https://device.pcloudy.com
  baseurl_source: declared
  description: The Xctest Automation API from Opkey — 6 operation(s) for xctest automation.
  name: Opkey Xctest Automation API
  phrasing_intents:
  - id: xctestBookDevice
    intent: Book a device for XCTest automation
    question: How do I reserve a real iOS device for XCTest automation?
  - id: xctestInitAutomation
    intent: Start XCTest on booked devices
    question: How do I kick off an XCTest suite on the devices I booked?
  - id: xctestStartServices
    intent: Start device logs and recording for XCTest
    question: How do I start device logs and performance data during XCTest?
  - id: xctestShareableLink
    intent: Get a shareable link to an XCTest report
    question: How do I share the XCTest automation report with my team?
  - id: xctestReleaseDevices
    intent: Release devices used for XCTest
    question: How do I release the devices after XCTest finishes?
  - id: xctestBookDevices
    intent: Book devices for XCTest automation
    question: How do I book real iOS devices for XCTest automation execution?
  phrasing_ops: 6
  slug: opkey-xctest-automation-api
artifact_total: 42
collections:
- collection_type: open
  name: pCloudy Device Cloud Apk Instrumentation API
  slug: open-opkey-apk-instrumentation-api
- collection_type: open
  name: pCloudy Device Cloud Apk Instrumentation Apis API
  slug: open-opkey-apk-instrumentation-apis-api
- collection_type: open
  name: pCloudy Device Cloud App Center Api API
  slug: open-opkey-app-center-api-api
- collection_type: open
  name: pCloudy Device Cloud App Control API
  slug: open-opkey-app-control-api
- collection_type: open
  name: pCloudy Device Cloud Appium Automation API
  slug: open-opkey-appium-automation-api
- collection_type: open
  name: pCloudy Device Cloud Authentication API
  slug: open-opkey-authentication-api
- collection_type: open
  name: pCloudy Device Cloud Device Booking & Session API
  slug: open-opkey-device-booking-session-api
- collection_type: open
  name: pCloudy Device Cloud Device Interaction API
  slug: open-opkey-device-interaction-api
- collection_type: open
  name: pCloudy Device Cloud File Management API
  slug: open-opkey-file-management-api
- collection_type: open
  name: pCloudy Device Cloud Generic API
  slug: open-opkey-generic-api
- collection_type: open
  name: pCloudy Device Cloud Network Simulation API
  slug: open-opkey-network-simulation-api
- collection_type: open
  name: pCloudy Device Cloud Performance API
  slug: open-opkey-performance-api
- collection_type: open
  name: pCloudy Device Cloud Resigning Apis API
  slug: open-opkey-resigning-apis-api
- collection_type: open
  name: pCloudy Device Cloud Session Media & Logs API
  slug: open-opkey-session-media-logs-api
- collection_type: open
  name: pCloudy Device Cloud Xctest Automation API
  slug: open-opkey-xctest-automation-api
common:
- group: commercial
  href: https://artifacts.apis.io/opkey/plans/opkey-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/opkey-plans-pricing.yml
- group: company
  title: ''
  type: Blog
  url: https://www.opkey.com/news
- group: company
  title: ''
  type: BlogRSS
  url: https://www.opkey.com/news/feed
- group: other
  href: https://artifacts.apis.io/opkey/capabilities/opkey-capability-edges.yml
  title: Opkey Business Capability Map
  type: CapabilityMap
  url: capabilities/opkey-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/opkey/overlays/opkey-pcloudy-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/opkey-pcloudy-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/opkey/agentic-access/opkey-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/opkey-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/opkey/security/opkey-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/opkey-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.opkey.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.pcloudy.com/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://content.pcloudy.com/apidocs/index.html
- group: start
  title: ''
  type: GettingStarted
  url: https://www.pcloudy.com/docs/mobile-app-testing/get-started
- group: company
  title: ''
  type: Blog
  url: https://www.opkey.com/blog
- group: operate
  title: ''
  type: Support
  url: https://customerhub.opkey.com/support/solutions
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Smart-Software-Testing-Solutions-Opkey
- group: start
  title: ''
  type: SignUp
  url: https://device.pcloudy.com/signup
- group: commercial
  title: ''
  type: Pricing
  url: https://www.pcloudy.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.opkey.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.opkey.com/privacy-policy
- group: auth
  title: ''
  type: Compliance
  url: https://www.opkey.com/security-and-trust
- group: agent
  href: https://artifacts.apis.io/opkey/llms/opkey-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/opkey-llms.txt
- group: build
  href: https://artifacts.apis.io/opkey/packages/opkey-packages.yml
  title: ''
  type: Packages
  url: packages/opkey-packages.yml
- group: build
  href: https://artifacts.apis.io/opkey/packages/opkey-packages.yml
  title: ''
  type: SDKs
  url: packages/opkey-packages.yml
- group: build
  href: https://artifacts.apis.io/opkey/cli/opkey-cli.yml
  title: ''
  type: CLI
  url: cli/opkey-cli.yml
- group: agent
  href: https://artifacts.apis.io/opkey/well-known/opkey-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/opkey-well-known.yml
- group: design
  href: https://artifacts.apis.io/opkey/conformance/opkey-conformance.yml
  title: ''
  type: Conformance
  url: conformance/opkey-conformance.yml
- group: design
  href: https://artifacts.apis.io/opkey/lifecycle/opkey-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/opkey-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/opkey/changelog/opkey-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/opkey-changelog.yml
- group: design
  href: https://artifacts.apis.io/opkey/conventions/opkey-conventions.yml
  title: ''
  type: Conventions
  url: conventions/opkey-conventions.yml
- group: start
  href: https://artifacts.apis.io/opkey/sandbox/opkey-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/opkey-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/opkey/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/opkey/terms/opkey-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/opkey-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/opkey/privacy/opkey-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/opkey-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/opkey/compliance/opkey-compliance.yml
  title: ''
  type: Attestations
  url: compliance/opkey-compliance.yml
- group: other
  href: https://artifacts.apis.io/opkey/eligibility/opkey-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/opkey-eligibility.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/smart-software-testing-solutions-opkey/datagen-toolset
created: '2026-08-04'
description: 'Opkey (Smart Software Testing Solutions, Inc.) is a US-headquartered Cloud Application Lifecycle Management and AI-powered test automation vendor for enterprise packaged applications. Its no-code platform ships pre-built automated tests and change-impact analysis for Oracle Cloud/EBS, Workday, Salesforce, SAP, Coupa, Veeva, UKG/Kronos and Microsoft Dynamics, alongside an agentic layer (Argus AI, Testing/Configuration/Training/Impact-Analysis/PMO agents, Release Advisor and Maestro). Opkey also operates pCloudy, the real-device mobile and browser testing cloud it acquired, which carries the company''s public developer surface: a documented REST API for device booking, app upload/install, device interaction, performance capture, network simulation, Appium/XCTest orchestration and APK instrumentation, plus a published pCloudy MCP server that exposes device booking, app management and QPilot AI test authoring as tools to MCP clients. The core Opkey product help and user guides
  sit behind a customer login; the pCloudy documentation, API reference and release notes are public.'
finops:
- has_sources: true
  method: derived
  name: Opkey Finops
  primary_unit: subscription
  service_category: ''
  slug: opkey-finops
  template: false
image: https://content.pcloudy.com/apidocs/pcloudy-logo.svg
layout: provider
mcp_servers:
- description: Local (stdio) MCP server; 36 tools listed.
  name: pCloudy-mcp-tool
  slug: pcloudy-mcp-tool
modified: '2026-10-06'
name: Opkey
nav: Providers
network: true
overview: 'Opkey publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 16 APIs, including Apk Instrumentation API, Apk Instrumentation Apis API, App Center Api, and 13 more. Tagged areas include Company, Testing, Test Automation, Quality Assurance, and DevOps.


  The Opkey catalog on APIs.io includes 1 Spectral governance ruleset.


  Opkey''s developer surface includes engineering blog, documentation, API reference, getting-started guide, support, signup flow, pricing, and 28 more developer resources.'
plans:
- name: Opkey Plans Pricing
  plan_count: 6
  slug: opkey-plans-pricing
- name: Opkey Price Estimates
  plan_count: 0
  slug: opkey-price-estimates
random_paper: 32
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Opkey API Rules
  rule_count: 63
  severity_counts:
    error: 55
    hint: 0
    info: 1
    warn: 7
  slug: opkey-rules
score:
  band: strong
  composite: 61.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.16
      facet: regulatory
      mean: 15.1
      score: 22.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 60.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.35
  coverage:
    artifact_dirs: 39
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 89.4
    contract_governance: 31.8
    contract_quality: 62.3
    developer_ergonomics: 69.2
    discoverability: 73.2
    operational_transparency: 19.0
  previous_composite: 61.4
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 15
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/opkey/opkey-2026-08-07T190728.png
security:
- kind: authentication
  name: Opkey Authentication
  slug: opkey-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Opkey Domain Security
  slug: opkey-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: Book a pCloudy device and exercise an app on it
  slug: opkey-book-device-and-run-app
  url: https://artifacts.apis.io/opkey/skills/opkey-book-device-and-run-app.md
- name: Resign an iOS build (or instrument an APK) for pCloudy devices
  slug: opkey-prepare-ios-build
  url: https://artifacts.apis.io/opkey/skills/opkey-prepare-ios-build.md
- name: Run an Appium automation session on pCloudy devices
  slug: opkey-run-appium-session
  url: https://artifacts.apis.io/opkey/skills/opkey-run-appium-session.md
slug: opkey
tags:
- Company
- Testing
- Test Automation
- Quality Assurance
- DevOps
- Continuous Integration
- Mobile Testing
- Device Cloud
- ERP
- Artificial Intelligence
- Agents
- MCP
- Developer Tools
website: https://www.opkey.com/
---
