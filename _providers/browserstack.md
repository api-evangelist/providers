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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: quarter
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 45.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: BrowserStack Agentic Access
  operation_count: 18
  slug: browserstack-agentic-access
  summary_line: 18 operations · 7 acting
api_count: 1
apis:
- description: Give your users a seamless experience by testing on 20,000 real devices.Dont compromise with emulators and simulators.
  name: BrowserStack
  slug: browserstack
- description: The BrowserStack Automate REST API provides access to plan, project, build, and session details for Selenium-based automated testing on real browsers and devices. It enables managing test sessions, re
  name: BrowserStack Automate API
  slug: automate-api
- description: The BrowserStack App Automate REST API enables running mobile automation tests and integrating CI/CD pipelines with BrowserStack. It supports Appium, Espresso, XCUITest, Flutter, Detox, and Maestro fr
  name: BrowserStack App Automate API
  slug: app-automate-api
- description: The BrowserStack Screenshots API enables headless screenshot creation for any URL across 3000+ real browser and OS combinations. It supports generating, managing, and retrieving screenshots via REST e
  name: BrowserStack Screenshots API
  slug: screenshots-api
- description: The BrowserStack App Live REST API supports uploading, viewing, and deleting mobile apps via command line or automation scripts. It enables managing .apk, .aab, and .ipa files for manual testing on re
  name: BrowserStack App Live API
  slug: app-live-api
- description: The BrowserStack Local Testing API helps manage and debug multiple Local Testing connections. It provides endpoints to list active binary instances, retrieve instance details, and disconnect running b
  name: BrowserStack Local Testing API
  slug: local-testing-api
- description: The BrowserStack Automate TurboScale REST API provides access to projects, builds, sessions, grids, and browser information for tests run on BrowserStack TurboScale infrastructure, including self-host
  name: BrowserStack Automate TurboScale API
  slug: automate-turboscale-api
- description: The BrowserStack Test Management API provides REST access to manage test projects, folders, test cases, test runs, test plans, test results, attachments, configurations, and custom fields for organizi
  name: BrowserStack Test Management API
  slug: test-management-api
- description: The BrowserStack Test Reporting and Analytics API provides programmatic access to upload JUnit XML and Allure reports, manage projects and builds, retrieve test executions, and check Quality Gate stat
  name: BrowserStack Test Reporting and Analytics API
  slug: test-reporting-and-analytics-api
- description: The BrowserStack Accessibility Testing API provides REST access to workflow analyzer, assisted tests, website scanner, and automated tests results for identifying and managing accessibility issues acr
  name: BrowserStack Accessibility Testing API
  slug: accessibility-testing-api
- description: The BrowserStack Percy API provides REST access for managing visual testing projects, builds, snapshots, Visual Git synchronization, and Visual Scanner capabilities to detect visual regressions across
  name: BrowserStack Percy API
  slug: percy-api
- description: The BrowserStack App Percy API provides automated visual testing for mobile applications across real iOS and Android devices, enabling teams to detect visual regressions and deploy with confidence.
  name: BrowserStack App Percy API
  slug: app-percy-api
- description: The BrowserStack User Management REST API enables enterprise account management including creating and managing users, teams, service accounts, usage reports, and audit logs. It requires an Enterprise
  name: BrowserStack User Management API
  slug: user-management-api
- description: The BrowserStack JavaScript Testing API provides HTTPS-based access to run JavaScript unit tests across 3000+ real desktop and mobile browsers in the cloud. It supports popular test frameworks includi
  name: BrowserStack JavaScript Testing API
  slug: javascript-testing-api
- description: The BrowserStack App Accessibility REST API enables programmatic access to accessibility data for mobile app projects and builds. It provides endpoints for retrieving accessibility results from automa
  name: BrowserStack App Accessibility Testing API
  slug: app-accessibility-testing-api
- description: The BrowserStack Low Code Automation REST API enables triggering test suite executions and retrieving build statuses for CI/CD pipeline integration. It also supports exporting low-code tests as code i
  name: BrowserStack Low Code Automation API
  slug: low-code-automation-api
- baseURL: https://api.browserstack.com
  baseurl_source: declared
  description: Operations on Automate access keys.
  name: BrowserStack AccessKey API
  phrasing_intents:
  - id: recycleAccessKey
    intent: Rotate the Automate access key
    question: How do I rotate my BrowserStack Automate access key if it leaked?
  phrasing_ops: 1
  slug: browserstack-accesskey-api
- baseURL: https://api.browserstack.com
  baseurl_source: declared
  description: Operations describing supported browsers and devices.
  name: BrowserStack Browsers API
  phrasing_intents:
  - id: getBrowsers
    intent: List supported browsers, OS and real devices
    question: Which browsers and operating systems can I run Automate tests on in BrowserStack?
  phrasing_ops: 1
  slug: browserstack-browsers-api
- baseURL: https://api.browserstack.com
  baseurl_source: declared
  description: Operations on Automate builds.
  name: BrowserStack Builds API
  phrasing_intents:
  - id: listBuilds
    intent: List recent test builds
    question: How do I see my recent BrowserStack Automate builds?
  - id: updateBuild
    intent: Rename a test build
    question: Can I rename a build after its tests have run?
  - id: deleteBuild
    intent: Delete a test build
    question: How do I delete an old build from my Automate dashboard?
  phrasing_ops: 3
  slug: browserstack-builds-api
- baseURL: https://api.browserstack.com
  baseurl_source: declared
  description: Operations describing the current Automate subscription plan and capacity.
  name: BrowserStack Plan API
  phrasing_intents:
  - id: getPlan
    intent: Check Automate plan capacity and usage
    question: How many parallel sessions does my BrowserStack Automate plan allow?
  phrasing_ops: 1
  slug: browserstack-plan-api
- baseURL: https://api.browserstack.com
  baseurl_source: declared
  description: Operations on Automate projects.
  name: BrowserStack Projects API
  phrasing_intents:
  - id: listProjects
    intent: List Automate projects
    question: What projects do I have in BrowserStack Automate?
  - id: getProject
    intent: Get details of one project
    question: How do I look up the details of a single Automate project?
  - id: updateProject
    intent: Rename a project
    question: Can I rename an existing Automate project?
  - id: deleteProject
    intent: Delete an empty project
    question: How do I delete an Automate project?
  - id: getProjectBadgeKey
    intent: Get a project's status badge key
    question: How do I get the status badge key to show build status in my README?
  phrasing_ops: 5
  slug: browserstack-projects-api
- baseURL: https://api.browserstack.com
  baseurl_source: declared
  description: Operations on Automate sessions.
  name: BrowserStack Sessions API
  phrasing_intents:
  - id: listBuildSessions
    intent: List the test sessions in a build
    question: How do I see all the test sessions that ran in one build?
  - id: getSession
    intent: Get details of one test session
    question: How do I look up a single Automate session's details and status?
  - id: updateSession
    intent: Mark a session passed or failed
    question: How do I mark a BrowserStack session as passed or failed from my test script?
  - id: deleteSession
    intent: Delete a test session
    question: How do I delete a single test session and its recordings?
  - id: getSessionLogs
    intent: Download a session's Selenium logs
    question: Where can I get the Selenium command logs for a test run?
  - id: getSessionNetworkLogs
    intent: Download a session's network logs (HAR)
    question: How do I get the HAR file of network traffic from a test session?
  - id: getSessionConsoleLogs
    intent: Download a session's browser console logs
    question: What JavaScript errors showed up in the browser console during my test?
  phrasing_ops: 7
  slug: browserstack-sessions-api
artifact_total: 43
collections:
- collection_type: open
  name: BrowserStack Automate REST AccessKey API
  slug: open-browserstack-accesskey-api
- collection_type: open
  name: BrowserStack Automate REST AccessKey Browsers API
  slug: open-browserstack-browsers-api
- collection_type: open
  name: BrowserStack Automate REST AccessKey Builds API
  slug: open-browserstack-builds-api
- collection_type: open
  name: BrowserStack Automate REST AccessKey Plan API
  slug: open-browserstack-plan-api
- collection_type: open
  name: BrowserStack Automate REST AccessKey Projects API
  slug: open-browserstack-projects-api
- collection_type: open
  name: BrowserStack Automate REST AccessKey Sessions API
  slug: open-browserstack-sessions-api
- collection_type: open
  name: BrowserStack Automate REST API
  slug: open-browserstack
common:
- group: commercial
  href: https://artifacts.apis.io/browserstack/finops/browserstack-finops.yml
  title: ''
  type: FinOps
  url: finops/browserstack-finops.yml
- group: other
  href: https://artifacts.apis.io/browserstack/capabilities/browserstack-capability-edges.yml
  title: BrowserStack Business Capability Map
  type: CapabilityMap
  url: capabilities/browserstack-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/browserstack/agentic-access/browserstack-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/browserstack-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/browserstack/security/browserstack-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/browserstack-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/browserstack/security/browserstack-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/browserstack-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/browserstack/authentication/browserstack-authentication.yml
  title: ''
  type: Authentication
  url: authentication/browserstack-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/browserstack
- group: company
  title: ''
  type: Website
  url: https://www.browserstack.com
- group: start
  title: ''
  type: Portal
  url: https://www.browserstack.com/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://www.browserstack.com/docs
- group: auth
  title: ''
  type: Authentication
  url: https://www.browserstack.com/docs/automate/api-reference/selenium/introduction#authentication
- group: operate
  title: ''
  type: StatusPage
  url: https://status.browserstack.com
- group: company
  title: ''
  type: Blog
  url: https://www.browserstack.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.browserstack.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.browserstack.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.browserstack.com/privacy
- group: start
  title: ''
  type: Signup
  url: https://www.browserstack.com/users/sign_up
- group: start
  title: ''
  type: Login
  url: https://www.browserstack.com/users/sign_in
- group: operate
  title: ''
  type: Contact
  url: https://www.browserstack.com/contact
- group: operate
  title: ''
  type: Support
  url: https://www.browserstack.com/support
- group: build
  title: ''
  type: Integrations
  url: https://www.browserstack.com/integrations
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.browserstack.com/release-notes/en
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/browserstack
- group: operate
  title: ''
  type: Community
  url: https://www.browserstack.com/community
- group: auth
  title: ''
  type: Security
  url: https://www.browserstack.com/vulnerability-disclosure-program
- group: build
  title: ''
  type: Developer Tools
  url: https://www.browserstack.com/docs/browserstack-mcp-server/overview
- group: agent
  href: https://artifacts.apis.io/browserstack/well-known/browserstack-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/browserstack-well-known.yml
- group: build
  href: https://artifacts.apis.io/browserstack/packages/browserstack-packages.yml
  title: ''
  type: Packages
  url: packages/browserstack-packages.yml
- group: build
  href: https://artifacts.apis.io/browserstack/packages/browserstack-packages.yml
  title: ''
  type: SDKs
  url: packages/browserstack-packages.yml
- group: agent
  href: https://artifacts.apis.io/browserstack/mcp/browserstack-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/browserstack-mcp.yml
- group: build
  href: https://artifacts.apis.io/browserstack/mcp/browserstack-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/browserstack-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/browserstack/llms/browserstack-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/browserstack-llms.txt
- group: design
  href: https://artifacts.apis.io/browserstack/conformance/browserstack-conformance.yml
  title: ''
  type: Conformance
  url: conformance/browserstack-conformance.yml
- group: auth
  href: https://artifacts.apis.io/browserstack/security/browserstack-trust-center.yml
  title: ''
  type: Compliance
  url: security/browserstack-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/browserstack/security/browserstack-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/browserstack-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/browserstack/errors/browserstack-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/browserstack-problem-types.yml
- group: design
  href: https://artifacts.apis.io/browserstack/lifecycle/browserstack-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/browserstack-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/browserstack/conventions/browserstack-conventions.yml
  title: ''
  type: Conventions
  url: conventions/browserstack-conventions.yml
- group: operate
  href: https://artifacts.apis.io/browserstack/changelog/browserstack-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/browserstack-changelog.yml
- group: build
  href: https://artifacts.apis.io/browserstack/cli/browserstack-cli.yml
  title: ''
  type: CLI
  url: cli/browserstack-cli.yml
- group: design
  href: https://artifacts.apis.io/browserstack/data-model/browserstack-data-model.yml
  title: ''
  type: DataModel
  url: data-model/browserstack-data-model.yml
- group: agent
  href: https://artifacts.apis.io/browserstack/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/browserstack/rate-limits/browserstack-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/browserstack-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/browserstack/plans/browserstack-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/browserstack-plans-pricing.yml
- group: docs
  title: ''
  type: Documentation
  url: https://www.browserstack.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://www.browserstack.com/docs/automate/api-reference/selenium/introduction
- group: commercial
  href: https://artifacts.apis.io/browserstack/terms/browserstack-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/browserstack-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/browserstack/privacy/browserstack-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/browserstack-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/browserstack/compliance/browserstack-compliance.yml
  title: ''
  type: Attestations
  url: compliance/browserstack-compliance.yml
- group: other
  href: https://artifacts.apis.io/browserstack/eligibility/browserstack-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/browserstack-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/browserstack/data-license/browserstack-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/browserstack-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/browserstack/agent-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/browserstack/browserstack-cursor-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/browserstack/ai-tfa-plugins
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/browserstack/mcp-server
created: '2025-02-17'
description: BrowserStack provides instant access to 3,500+ real desktop browsers and 30,000+ real mobile device units for manual and automated software testing. Its products span cross-browser testing (Live, Automate), mobile app testing (App Live, App Automate), visual regression testing (Percy, App Percy), accessibility testing, test management, test reporting and analytics, and low-code automation. Each product exposes its own REST API on its own host, and BrowserStack ships an official Model Context Protocol server — hosted at mcp.browserstack.com and distributed as an npm package — carrying 44 tools across those products.
finops:
- has_sources: true
  method: derived
  name: BrowserStack Finops
  primary_unit: 5 users
  service_category: ''
  slug: browserstack-finops
  template: false
image: https://www.browserstack.com/images/browserstack-logo.svg
layout: provider
mcp_servers:
- description: BrowserStack's official Model Context Protocol server. It exposes 44 tools covering Test Management, Automate/App Automate SDK setup, Observability, Live and App Live manual sessions, Accessibility sc
  name: BrowserStack MCP Server
  slug: browserstack-mcp-server
modified: '2026-09-04'
name: BrowserStack
nav: Providers
network: true
overview: 'BrowserStack publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 22 APIs, including AccessKey API, Browsers API, Builds API, and 19 more. Tagged areas include Accessibility, Appium, Application, Automation, and CI/CD.


  The BrowserStack catalog on APIs.io includes 1 Spectral governance ruleset.


  BrowserStack''s developer surface includes authentication, developer portal, getting-started guide, engineering blog, pricing, signup flow, support, and 48 more developer resources.'
plans:
- name: BrowserStack Plans Pricing
  plan_count: 18
  slug: browserstack-plans-pricing
- name: BrowserStack Price Estimates
  plan_count: 0
  slug: browserstack-price-estimates
random_paper: 26
rate_limits:
- limit_count: 6
  name: BrowserStack Rate Limits
  slug: browserstack-rate-limits
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: BrowserStack API Rules
  rule_count: 60
  severity_counts:
    error: 56
    hint: 0
    info: 2
    warn: 2
  slug: browserstack-rules
score:
  band: exemplar
  composite: 69.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.08
      facet: regulatory
      mean: 15.1
      score: 35.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 67.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 69.8
  coverage:
    artifact_dirs: 39
    catalog_earned: 63.5
    catalog_earned_first_party: 24.0
    catalog_gap: 51.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 97.9
    contract_governance: 31.8
    contract_quality: 53.3
    developer_ergonomics: 73.8
    discoverability: 66.7
    operational_transparency: 71.4
  previous_composite: 69.8
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/browserstack/browserstack-2026-06-20T173725.png
security:
- kind: authentication
  name: BrowserStack Authentication
  slug: browserstack-authentication
  summary_line: http/oauth2/openIdConnect · 5 schemes
- kind: domain-security
  name: BrowserStack Domain Security
  slug: browserstack-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: BrowserStack Vulnerability Disclosure
  slug: browserstack-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: BrowserStack Trust Center
  slug: browserstack-trust-center
  summary_line: SOC 2, GDPR
skill_count: 3
skills:
- name: browserstack-check-capacity-before-run
  slug: browserstack-check-capacity-before-run
  url: https://artifacts.apis.io/browserstack/skills/browserstack-check-capacity-before-run.md
- name: browserstack-rotate-access-key
  slug: browserstack-rotate-access-key
  url: https://artifacts.apis.io/browserstack/skills/browserstack-rotate-access-key.md
- name: browserstack-triage-failed-build
  slug: browserstack-triage-failed-build
  url: https://artifacts.apis.io/browserstack/skills/browserstack-triage-failed-build.md
slug: browserstack
tags:
- Accessibility
- Appium
- Application
- Automation
- CI/CD
- Cross-Browser Testing
- Enterprise
- JavaScript
- Low-Code
- Mobile Testing
- QA
- Regression Testing
- Selenium
- Testing
- Unit Testing
- Visual Testing
website: https://www.browserstack.com
---
