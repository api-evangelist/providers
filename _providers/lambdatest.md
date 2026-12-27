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
    cli: half
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: verified
    mcp_tool_quality: three_quarters
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 54.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 20
  human_in_the_loop: 3
  name: TestMu AI Agentic Access
  operation_count: 52
  slug: lambdatest-agentic-access
  summary_line: 52 operations · 20 acting · 3 human-in-the-loop
api_count: 2
apis:
- description: REST API for managing mobile app test automation on real devices and emulators/simulators. Supports uploading iOS (.ipa) and Android (.apk/.aab) apps, listing devices by region, managing app versions,
  name: LambdaTest App Automation API
  slug: app-automation-api
- description: REST API for the HyperExecute AI-native test orchestration platform. Provides endpoints for triggering distributed test jobs, monitoring job status, fetching artifacts, and retrieving execution analyt
  name: LambdaTest HyperExecute API
  slug: hyperexecute-api
- baseURL: https://api.lambdatest.com
  baseurl_source: declared
  description: The Autoheal Command Logs API from LambdaTest — 1 operation(s) for autoheal command logs.
  name: LambdaTest Autoheal Command Logs API
  phrasing_intents:
  - id: getSeleniumAutohealedData
    intent: Get autohealed commands for a Selenium test
    question: Which locators were auto-healed during my Selenium test run?
  phrasing_ops: 1
  slug: lambdatest-autoheal-command-logs-api
- baseURL: https://api.lambdatest.com
  baseurl_source: declared
  description: The Build API from LambdaTest — 3 operation(s) for build.
  name: LambdaTest Build API
  phrasing_intents:
  - id: builds
    intent: List test builds
    question: Which test builds have run in my account?
  - id: singlebuild
    intent: Get a test build's details
    question: What are the details of one specific test build?
  - id: status_ind
    intent: Delete a test build
    question: How do I remove a finished test build from my dashboard?
  - id: build_id
    intent: Rename or change a build's status
    question: Can I rename a test build?
  - id: putBuildStop
    intent: Stop a running test build
    question: How do I stop a test build that is still running?
  phrasing_ops: 5
  slug: lambdatest-build-api
- baseURL: https://api.lambdatest.com
  baseurl_source: declared
  description: The extensions API from LambdaTest — 2 operation(s) for extensions.
  name: LambdaTest Extensions API
  phrasing_intents:
  - id: ListExtension
    intent: List uploaded browser extensions
    question: Which browser extensions have I uploaded to LambdaTest storage?
  - id: UploadExtensions
    intent: Upload a browser extension
    question: How do I upload a browser extension as a zip file?
  - id: deleteFilesExtensionsDelete
    intent: Delete an uploaded extension
    question: How do I remove an extension from LambdaTest storage?
  phrasing_ops: 3
  slug: lambdatest-extensions-api
- baseURL: https://api.lambdatest.com
  baseurl_source: declared
  description: The Fetch Build Screenshots API from LambdaTest — 1 operation(s) for fetch build screenshots.
  name: LambdaTest Fetch Build Screenshots API
  phrasing_intents:
  - id: getBuildScreenshots
    intent: Get screenshots from a SmartUI build
    question: How do I fetch all screenshots taken during a SmartUI build?
  phrasing_ops: 1
  slug: lambdatest-fetch-build-screenshots-api
- baseURL: https://api.lambdatest.com
  baseurl_source: declared
  description: The Geolocation API from LambdaTest — 1 operation(s) for geolocation.
  name: LambdaTest Geolocation API
  phrasing_intents:
  - id: getGeoLocationIps
    intent: List geolocation IP ranges
    question: Which IP ranges can I use for a specific country's geolocation tests?
  phrasing_ops: 1
  slug: lambdatest-geolocation-api
- baseURL: https://api.lambdatest.com
  baseurl_source: declared
  description: The Get Build Status API from LambdaTest — 1 operation(s) for get build status.
  name: LambdaTest Get Build Status API
  phrasing_intents:
  - id: getBuildStatus
    intent: Get a build's status and screenshot counts
    question: Has my build finished and how many screenshots passed, failed or skipped?
  phrasing_ops: 1
  slug: lambdatest-get-build-status-api
- baseURL: https://api.lambdatest.com
  baseurl_source: declared
  description: The Get Screenshot Status API from LambdaTest — 1 operation(s) for get screenshot status.
  name: LambdaTest Get Screenshot Status API
  phrasing_intents:
  - id: getScreenshotBuildStatus
    intent: Get the status of a build's screenshots
    question: Have all the screenshots for a build finished processing?
  phrasing_ops: 1
  slug: lambdatest-get-screenshot-status-api
- baseURL: https://api.lambdatest.com
  baseurl_source: declared
  description: The Lighthouse API from LambdaTest — 1 operation(s) for lighthouse.
  name: LambdaTest Lighthouse API
  phrasing_intents:
  - id: getLighthouseReportBySessionId
    intent: Get a Lighthouse performance report
    question: Can I download the Lighthouse performance report for a session?
  phrasing_ops: 1
  slug: lambdatest-lighthouse-api
- baseURL: https://api.lambdatest.com
  baseurl_source: declared
  description: The Organisation API from LambdaTest — 1 operation(s) for organisation.
  name: LambdaTest Organisation API
  phrasing_intents:
  - id: getOrgConcurrency
    intent: Get organisation concurrency
    question: How many parallel test runs can my organisation run at once?
  phrasing_ops: 1
  slug: lambdatest-organisation-api
- baseURL: https://api.lambdatest.com
  baseurl_source: declared
  conformant_ops: 0
  description: The platforms API from LambdaTest — 1 operation(s) for platforms.
  name: LambdaTest Platforms API
  phrasing_intents:
  - id: getPlatforms
    intent: List supported platforms and browsers
    question: Which operating systems and browsers can I run my Selenium tests on?
  phrasing_ops: 1
  slug: lambdatest-platforms-api
- baseURL: https://api.lambdatest.com
  baseurl_source: declared
  description: The prerun API from LambdaTest — 4 operation(s) for prerun.
  name: LambdaTest Prerun API
  phrasing_intents:
  - id: ListFiles
    intent: List pre run files
    question: Which pre run scripts have I uploaded to LambdaTest storage?
  - id: UploadPrerun
    intent: Upload pre run and post run scripts
    question: How do I upload a script that runs before my test starts?
  - id: deleteFilesDelete
    intent: Delete a pre run script
    question: How do I remove a pre run script from storage?
  - id: postFilesValidate
    intent: Check if a pre run script is approved
    question: Has my pre run script been approved yet?
  - id: putFilesDownload
    intent: Download a pre run script
    question: Can I download a pre run script I uploaded?
  phrasing_ops: 5
  slug: lambdatest-prerun-api
- baseURL: https://api.lambdatest.com
  baseurl_source: declared
  description: The Resolution API from LambdaTest — 1 operation(s) for resolution.
  name: LambdaTest Resolution API
  phrasing_intents:
  - id: getResolutions
    intent: List supported platform resolutions
    question: Which screen resolutions can I run my Selenium tests on?
  phrasing_ops: 1
  slug: lambdatest-resolution-api
- baseURL: https://api.lambdatest.com
  baseurl_source: declared
  description: The Session API from LambdaTest — 13 operation(s) for session.
  name: LambdaTest Session API
  phrasing_intents:
  - id: sessions
    intent: List test sessions
    question: Which Selenium test sessions have failed in my build?
  - id: getSessionsBySessionId
    intent: Get a test session's details
    question: What OS, browser and version did a session run on?
  - id: deleteSessionsBySessionId
    intent: Delete a test session
    question: How do I remove a failed test session?
  - id: patchSessionsBySessionId
    intent: Update a test session
    question: Can I rename a test session or change its status?
  - id: putSessionsBySessionIdStop
    intent: Stop a test session
    question: How do I stop a Selenium session that's still running?
  - id: getSessionsBySessionIdScreenshots
    intent: Download a session's screenshots
    question: Can I download all step-by-step screenshots of a test session?
  - id: getSessionsBySessionIdVideo
    intent: Download a session's recorded video
    question: How do I download the recorded video of a test session?
  - id: session
    intent: Get a session's command logs
    question: What commands did my test session execute?
  phrasing_ops: 15
  slug: lambdatest-session-api
- baseURL: https://api.lambdatest.com
  baseurl_source: declared
  description: The Session Logs (V2) API from LambdaTest — 6 operation(s) for session logs (v2).
  name: LambdaTest Session Logs (V2) API
  phrasing_intents:
  - id: sessionCommandLogs(V2)
    intent: Download a session's command logs
    question: How do I get the Selenium commands a test session ran?
  - id: sessionRawLogs(V2)
    intent: Get a session's Selenium or Appium log
    question: How do I see the raw Selenium or Appium grid requests and responses for a session?
  - id: sessionNetworkLogs(V2)
    intent: Get a session's network request log
    question: How do I see every URL a test session requested?
  - id: sessionBrowserLogs(V2)
    intent: Get a session's browser console log
    question: How do I see browser console errors from a test session?
  - id: sessionNetworkHarLogs(V2)
    intent: Get a session's network HAR log
    question: How do I get the network HAR log of a session?
  - id: sessionNetworkFullHarLogs(V2)
    intent: Get a session's full HAR log with content
    question: How do I get the full HAR log of a session including request and response bodies?
  phrasing_ops: 6
  slug: lambdatest-session-logs-v2-api
- baseURL: https://api.lambdatest.com
  baseurl_source: declared
  description: The Test API from LambdaTest — 2 operation(s) for test.
  name: LambdaTest Test API
  phrasing_intents:
  - id: UploadTestExceptionLogs
    intent: Upload assertion logs for a test
    question: How do I upload assertion logs for a failed test?
  - id: getTestByTestIdVideo
    intent: Get the recorded video of a test
    question: Can I download the recorded video of a test?
  phrasing_ops: 2
  slug: lambdatest-test-api
- baseURL: https://api.lambdatest.com
  baseurl_source: declared
  description: The tunnel API from LambdaTest — 2 operation(s) for tunnel.
  name: LambdaTest Tunnel API
  phrasing_intents:
  - id: getTunnels
    intent: List my running tunnels
    question: Which tunnels are running on my LambdaTest account?
  - id: deleteTunnelsByTunnelId
    intent: Stop a running tunnel
    question: How do I stop a tunnel that's no longer needed?
  phrasing_ops: 2
  slug: lambdatest-tunnel-api
- baseURL: https://api.lambdatest.com
  baseurl_source: declared
  description: The Upload Screenshots API from LambdaTest — 1 operation(s) for upload screenshots.
  name: LambdaTest Upload Screenshots API
  phrasing_intents:
  - id: postV2Upload
    intent: Upload local screenshots to SmartUI
    question: How do I upload locally captured screenshots to SmartUI for visual regression?
  phrasing_ops: 1
  slug: lambdatest-upload-screenshots-api
- baseURL: https://api.lambdatest.com
  baseurl_source: declared
  description: The user-files API from LambdaTest — 3 operation(s) for user-files.
  name: LambdaTest User Files API
  phrasing_intents:
  - id: ListUserFiles
    intent: List files uploaded to Lambda storage
    question: Which files have I uploaded to Lambda storage?
  - id: UploadUserFiles
    intent: Upload files to Lambda storage
    question: How do I upload my test files to Lambda storage?
  - id: deleteUserFilesDelete
    intent: Delete files from Lambda storage
    question: Can I remove a file I uploaded to Lambda storage?
  - id: putUserFilesDownload
    intent: Download a file from Lambda storage
    question: How do I download a file I stored in Lambda storage?
  phrasing_ops: 4
  slug: lambdatest-user-files-api
artifact_total: 122
collections:
- collection_type: open
  name: TestMu AI SmartUI API Documentation Autoheal Command Logs API
  slug: open-lambdatest-autoheal-command-logs-api
- collection_type: open
  name: TestMu AI SmartUI API Documentation Autoheal Command Logs Build API
  slug: open-lambdatest-build-api
- collection_type: open
  name: TestMu AI SmartUI API Documentation Autoheal Command Logs extensions API
  slug: open-lambdatest-extensions-api
- collection_type: open
  name: TestMu AI SmartUI API Documentation Autoheal Command Logs Fetch Build Screenshots API
  slug: open-lambdatest-fetch-build-screenshots-api
- collection_type: open
  name: TestMu AI SmartUI API Documentation Autoheal Command Logs Geolocation API
  slug: open-lambdatest-geolocation-api
- collection_type: open
  name: TestMu AI SmartUI API Documentation Autoheal Command Logs Get Build Status API
  slug: open-lambdatest-get-build-status-api
- collection_type: open
  name: TestMu AI SmartUI API Documentation Autoheal Command Logs Get Screenshot Status API
  slug: open-lambdatest-get-screenshot-status-api
- collection_type: open
  name: TestMu AI SmartUI API Documentation Autoheal Command Logs Lighthouse API
  slug: open-lambdatest-lighthouse-api
- collection_type: open
  name: TestMu AI SmartUI API Documentation Autoheal Command Logs Organisation API
  slug: open-lambdatest-organisation-api
- collection_type: open
  name: TestMu AI SmartUI API Documentation Autoheal Command Logs platforms API
  slug: open-lambdatest-platforms-api
- collection_type: open
  name: TestMu AI SmartUI API Documentation Autoheal Command Logs prerun API
  slug: open-lambdatest-prerun-api
- collection_type: open
  name: TestMu AI SmartUI API Documentation Autoheal Command Logs Resolution API
  slug: open-lambdatest-resolution-api
- collection_type: open
  name: TestMu AI SmartUI API Documentation Autoheal Command Logs Session API
  slug: open-lambdatest-session-api
- collection_type: open
  name: TestMu AI SmartUI API Documentation Autoheal Command Logs Session Logs (V2) API
  slug: open-lambdatest-session-logs-v2-api
- collection_type: open
  name: TestMu AI SmartUI API Documentation Autoheal Command Logs Test API
  slug: open-lambdatest-test-api
- collection_type: open
  name: TestMu AI SmartUI API Documentation Autoheal Command Logs tunnel API
  slug: open-lambdatest-tunnel-api
- collection_type: open
  name: TestMu AI SmartUI API Documentation Autoheal Command Logs Upload Screenshots API
  slug: open-lambdatest-upload-screenshots-api
- collection_type: open
  name: TestMu AI SmartUI API Documentation Autoheal Command Logs user-files API
  slug: open-lambdatest-user-files-api
common:
- group: design
  href: https://artifacts.apis.io/lambdatest/rules/lambdatest-rules.yml
  title: ''
  type: Spectral
  url: rules/lambdatest-rules.yml
- group: design
  href: https://artifacts.apis.io/lambdatest/rules/lambdatest-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/lambdatest-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/lambdatest/json-ld/lambdatest-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/lambdatest-context.jsonld
- group: design
  href: https://artifacts.apis.io/lambdatest/vocabulary/lambdatest-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/lambdatest-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/lambdatest/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/lambdatest/data-model/lambdatest-data-model.yml
  title: ''
  type: DataModel
  url: data-model/lambdatest-data-model.yml
- group: build
  href: https://artifacts.apis.io/lambdatest/cli/lambdatest-cli.yml
  title: ''
  type: CLI
  url: cli/lambdatest-cli.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.testmuai.com/trust/
- group: design
  href: https://artifacts.apis.io/lambdatest/errors/lambdatest-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/lambdatest-problem-types.yml
- group: design
  href: https://artifacts.apis.io/lambdatest/conformance/lambdatest-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lambdatest-conformance.yml
- group: agent
  href: https://artifacts.apis.io/lambdatest/llms/lambdatest-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lambdatest-llms.txt
- group: agent
  href: https://artifacts.apis.io/lambdatest/mcp/lambdatest-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/lambdatest-mcp.yml
- group: agent
  href: https://artifacts.apis.io/lambdatest/well-known/lambdatest-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lambdatest-well-known.yml
- group: other
  href: https://artifacts.apis.io/lambdatest/hosts/lambdatest-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lambdatest-hosts.yml
- group: build
  href: https://artifacts.apis.io/lambdatest/integrations/lambdatest-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/lambdatest-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/lambdatest/vendors/lambdatest-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lambdatest-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.testmuai.com/legal/terms-of-service/
- group: operate
  title: ''
  type: Support
  url: https://www.testmuai.com/support/faq/
- group: auth
  title: ''
  type: Security
  url: https://www.testmuai.com/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.testmuai.com/legal/privacy/
- group: company
  title: ''
  type: Newsroom
  url: https://www.testmuai.com/press/
- group: start
  title: ''
  type: Login
  url: https://www.testmuai.com/login/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.testmuai.com/support/docs/getting-started-with-kane-ai
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.lambdatest.com/automation/api/v1
- group: other
  href: https://artifacts.apis.io/lambdatest/capabilities/lambdatest-capability-edges.yml
  title: LambdaTest Business Capability Map
  type: CapabilityMap
  url: capabilities/lambdatest-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/lambdatest/agentic-access/lambdatest-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/lambdatest-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/lambdatest/security/lambdatest-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/lambdatest-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/lambdatest/security/lambdatest-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lambdatest-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/lambdatest/authentication/lambdatest-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lambdatest-authentication.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/LambdaTest/agent-skills
- group: company
  title: ''
  type: Website
  url: https://www.testmuai.com
- group: company
  title: ''
  type: Website
  url: https://www.lambdatest.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.lambdatest.com/support/docs/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/LambdaTest
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/lambdatest
- group: other
  title: ''
  type: X
  url: https://x.com/lambdatesting
- group: company
  title: ''
  type: Blog
  url: https://www.lambdatest.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.lambdatest.com/pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://status.lambdatest.com/
- group: commercial
  href: https://artifacts.apis.io/lambdatest/plans/lambdatest-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lambdatest-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/lambdatest/rate-limits/lambdatest-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/lambdatest-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/lambdatest/finops/lambdatest-finops.yml
  title: ''
  type: FinOps
  url: finops/lambdatest-finops.yml
- group: commercial
  href: https://artifacts.apis.io/lambdatest/terms/lambdatest-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/lambdatest-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/lambdatest/privacy/lambdatest-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/lambdatest-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/lambdatest/compliance/lambdatest-compliance.yml
  title: ''
  type: Attestations
  url: compliance/lambdatest-compliance.yml
- group: other
  href: https://artifacts.apis.io/lambdatest/eligibility/lambdatest-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/lambdatest-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/lambdatest/ai-preferences/lambdatest-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/lambdatest-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/lambdatest/data-license/lambdatest-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/lambdatest-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/lambdatest/kane-testing-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/lambdatest/browser-cloud-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/lambdatest/kane-cli
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/lambdatest/rook
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/lambdatest/rook-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/lambdatest/kane-cli-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/lambdatest/kane-claude-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/lambdatest/testmuai-cursor-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/lambdatest/documentation
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/lambdatest/mcp-server-guide
created: '2026-06-12'
description: TestMu AI (formerly LambdaTest; testmuai.com) is a cloud-based AI-powered test execution platform that enables developers and QA teams to run Selenium, Cypress, Playwright, and Appium automation tests across 3,000+ browser and OS combinations at scale. The platform provides live interactive cross-browser and real device testing, visual regression testing with SmartUI, and AI-native test orchestration via HyperExecute. LambdaTest exposes a suite of REST APIs for managing test sessions, uploading mobile apps, retrieving test results, and controlling tunnel connections, all secured with HTTP Basic Authentication using a username and access key. The platform serves over 2 million developers and testers across 10,000+ enterprise customers in 130 countries.
examples:
- key_count: 1
  name: TestMu AI Get Session Example
  slug: lambdatest-get-session-example
- key_count: 2
  name: TestMu AI List Builds Example
  slug: lambdatest-list-builds-example
- key_count: 2
  name: TestMu AI Smartui Build Status Example
  slug: lambdatest-smartui-build-status-example
finops:
- has_sources: true
  method: generated
  name: TestMu AI Finops
  primary_unit: ''
  service_category: Developer Tools / Quality Engineering
  slug: lambdatest-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/lambdatest.png
json_schemas:
- name: AutohealedCommandsResponse
  property_count: 3
  slug: lambdatest-autohealed-commands-response
- name: LambdaTest Build
  property_count: 11
  slug: lambdatest-build
- name: BuildScreenshotResponse
  property_count: 3
  slug: lambdatest-build-screenshot-response
- name: BuildStatusResponse
  property_count: 2
  slug: lambdatest-build-status-response
- name: CreatePrerunResponse
  property_count: 3
  slug: lambdatest-create-prerun-response
- name: DeleteBuildResponse
  property_count: 3
  slug: lambdatest-delete-build-response
- name: DeleteExtensionPayload
  property_count: 1
  slug: lambdatest-delete-extension-payload
- name: DeleteExtensionResponse
  property_count: 2
  slug: lambdatest-delete-extension-response
- name: DeletePrerunPayload
  property_count: 1
  slug: lambdatest-delete-prerun-payload
- name: DeleteUserFilePayload
  property_count: 1
  slug: lambdatest-delete-user-file-payload
- name: DeleteUserFileResponse
  property_count: 2
  slug: lambdatest-delete-user-file-response
- name: DownloadPrerunPayload
  property_count: 1
  slug: lambdatest-download-prerun-payload
- name: DownloadUserFilePayload
  property_count: 1
  slug: lambdatest-download-user-file-payload
- name: EditBuildResponse
  property_count: 3
  slug: lambdatest-edit-build-response
- name: EditBuild
  property_count: 2
  slug: lambdatest-edit-build
- name: GetGeolocationIps
  property_count: 3
  slug: lambdatest-get-geolocation-ips
- name: GetOrgConcurrency
  property_count: 2
  slug: lambdatest-get-org-concurrency
- name: GetPlatformResponse
  property_count: 3
  slug: lambdatest-get-platform-response
- name: GetResolutions
  property_count: 3
  slug: lambdatest-get-resolutions
- name: GetTunnelsResponse
  property_count: 3
  slug: lambdatest-get-tunnels-response
- name: LighthouseReportResponse
  property_count: 3
  slug: lambdatest-lighthouse-report-response
- name: ListBuildResponse
  property_count: 2
  slug: lambdatest-list-build-response
- name: ListExtensionResponse
  property_count: 2
  slug: lambdatest-list-extension-response
- name: ListUserFileResponse
  property_count: 2
  slug: lambdatest-list-user-file-response
- name: ListsTestsResponse
  property_count: 2
  slug: lambdatest-lists-tests-response
- name: LogNewResponse
  property_count: 3
  slug: lambdatest-log-new-response
- name: ScreenshotResponse
  property_count: 3
  slug: lambdatest-screenshot-response
- name: ScreenshotStatusBuildResponse
  property_count: 2
  slug: lambdatest-screenshot-status-build-response
- name: LambdaTest Session
  property_count: 24
  slug: lambdatest-session
- name: SingleBuildResponse
  property_count: 3
  slug: lambdatest-single-build-response
- name: LambdaTest SmartUI Build
  property_count: 10
  slug: lambdatest-smartui-build
- name: StopBuildResponse
  property_count: 3
  slug: lambdatest-stop-build-response
- name: StopSessionResponse
  property_count: 3
  slug: lambdatest-stop-session-response
- name: TunnelsDeleteResponse
  property_count: 2
  slug: lambdatest-tunnels-delete-response
- name: UpdateSessionPayload
  property_count: 5
  slug: lambdatest-update-session-payload
- name: UploadExceptionLog
  property_count: 1
  slug: lambdatest-upload-exception-log
- name: UploadExtensionPayload
  property_count: 1
  slug: lambdatest-upload-extension-payload
- name: UploadExtensionResponseData
  property_count: 3
  slug: lambdatest-upload-extension-response-data
- name: UploadPrerunPayload
  property_count: 3
  slug: lambdatest-upload-prerun-payload
- name: UploadScreenshotResponseV2
  property_count: 2
  slug: lambdatest-upload-screenshot-response-v2
- name: UploadTerminalFileResposeData
  property_count: 2
  slug: lambdatest-upload-terminal-file-respose-data
- name: UploadUserFilePayload
  property_count: 1
  slug: lambdatest-upload-user-file-payload
- name: UploadUserFilesResposeData
  property_count: 3
  slug: lambdatest-upload-user-files-respose-data
- name: ValidatePrerunPayload
  property_count: 1
  slug: lambdatest-validate-prerun-payload
- name: ValidatePrerunResponse
  property_count: 3
  slug: lambdatest-validate-prerun-response
- name: VideoResponse
  property_count: 4
  slug: lambdatest-video-response
jsonld:
- class_count: 5
  name: Lambdatest Context
  property_count: 38
  slug: lambdatest-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.lambdatest.com over HTTP.
  name: TestMu AI MCP Server
  slug: lambdatest
modified: '2026-06-12'
name: TestMu AI
nav: Providers
network: true
overview: 'TestMu AI publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 20 APIs, including LambdaTest Autoheal Command Logs API, LambdaTest Build API, LambdaTest Extensions API, and 17 more. Tagged areas include Testing, Cross-Browser Testing, Selenium, Cypress, and Playwright.


  The TestMu AI catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  TestMu AI''s developer surface includes CLI, support, getting-started guide, authentication, documentation, engineering blog, pricing, and 51 more developer resources.'
plans:
- name: TestMu AI Plans Pricing
  plan_count: 12
  slug: lambdatest-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 5
  name: TestMu AI Rate Limits
  slug: lambdatest-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: TestMu AI — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: lambdatest-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 55
  extends:
  - spectral:oas
  name: TestMu AI API Rules
  rule_count: 14
  severity_counts:
    error: 8
    hint: 0
    info: 1
    warn: 5
  slug: lambdatest-rules
score:
  band: strong
  composite: 60.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.24
      facet: regulatory
      mean: 15.1
      score: 30.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 58.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.1
  coverage:
    artifact_dirs: 42
    catalog_earned: 72.0
    catalog_earned_first_party: 0.0
    catalog_gap: 43.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 31.8
    contract_quality: 69.7
    developer_ergonomics: 55.2
    discoverability: 76.7
    operational_transparency: 28.6
  previous_composite: 60.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 18
    mcp: first-party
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
    score: 0.0
screenshot: https://apis.io/screenshots/lambdatest/lambdatest-2026-06-20T184255.png
security:
- kind: authentication
  name: TestMu AI Authentication
  slug: lambdatest-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: TestMu AI Domain Security
  slug: lambdatest-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: TestMu AI Trust Center
  slug: lambdatest-trust-center
  summary_line: GDPR
skill_count: 71
skills:
- name: api-ai-augmented
  slug: api-ai-augmented
- name: api-analyzer
  slug: api-analyzer
- name: api-compliance-checker
  slug: api-compliance-checker
- name: api-designer
  slug: api-designer
- name: api-documentation
  slug: api-documentation
- name: api-fetcher-specific-domains
  slug: api-fetcher-specific-domains
- name: api-graphql-grpc
  slug: api-graphql-grpc
- name: api-health-monitoring
  slug: api-health-monitoring
- name: api-inferrer-from-files
  slug: api-inferrer-from-files
- name: api-integration
  slug: api-integration
- name: api-mock-helper
  slug: api-mock-helper
- name: api-rate-limiting-helper
  slug: api-rate-limiting-helper
- name: api-sdk-generator
  slug: api-sdk-generator
- name: api-security-auth-pattern
  slug: api-security-auth-pattern
- name: api-to-testcase-generator
  slug: api-to-testcase-generator
- name: api-versioning-helper
  slug: api-versioning-helper
- name: appium-skill
  slug: appium-skill
- name: behat-skill
  slug: behat-skill
- name: behave-skill
  slug: behave-skill
- name: capybara-skill
  slug: capybara-skill
- name: cicd-pipeline-skill
  slug: cicd-pipeline-skill
- name: codeception-skill
  slug: codeception-skill
- name: cucumber-skill
  slug: cucumber-skill
- name: cypress-skill
  slug: cypress-skill
slug: lambdatest
tags:
- Testing
- Cross-Browser Testing
- Selenium
- Cypress
- Playwright
- Mobile Testing
- Automation
- QA
- Visual Regression
website: https://www.testmuai.com
---
