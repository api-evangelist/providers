---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 16
  human_in_the_loop: 1
  name: Appium Agentic Access
  operation_count: 32
  slug: appium-agentic-access
  summary_line: 32 operations · 16 acting · 1 human-in-the-loop
api_count: 13
apis:
- description: Standalone GUI inspector for mobile apps that communicates with an Appium server, enabling visual element inspection and XPath generation for test authoring.
  name: Appium Inspector
  slug: appium-inspector
- description: The primary Appium driver for Android automation, backed by Google's UiAutomator2 framework. Supports Android 5.0+ devices and emulators.
  name: Appium UiAutomator2 Driver
  slug: appium-uiautomator2-driver
- description: The primary Appium driver for iOS and tvOS automation, backed by Apple's XCTest framework. Supports iOS 12+ and macOS Sequoia.
  name: Appium XCUITest Driver
  slug: appium-xcuitest-driver
- baseURL: http://localhost:4723
  baseurl_source: declared
  description: W3C Actions API for complex input sequences
  name: Appium Actions API
  slug: appium-actions-api
- baseURL: http://localhost:4723
  baseurl_source: declared
  description: Dialog and alert handling
  name: Appium Alerts API
  slug: appium-alerts-api
- baseURL: http://localhost:4723
  baseurl_source: declared
  description: Appium-specific device commands (app management, files, keyboard)
  name: Appium Device API
  slug: appium-appium-device-api
- baseURL: http://localhost:4723
  baseurl_source: declared
  description: Appium session settings and capabilities
  name: Appium Session API
  slug: appium-appium-session-api
- baseURL: http://localhost:4723
  baseurl_source: declared
  description: Cookie management
  name: Appium Cookies API
  slug: appium-cookies-api
- baseURL: http://localhost:4723
  baseurl_source: declared
  description: Element discovery and interaction
  name: Appium Elements API
  slug: appium-elements-api
- baseURL: http://localhost:4723
  baseurl_source: declared
  description: Browser and app navigation commands
  name: Appium Navigation API
  slug: appium-navigation-api
- baseURL: http://localhost:4723
  baseurl_source: declared
  description: Screenshot capture
  name: Appium Screenshots API
  slug: appium-screenshots-api
- baseURL: http://localhost:4723
  baseurl_source: declared
  description: Server status and session listing
  name: Appium Server API
  slug: appium-server-api
- baseURL: http://localhost:4723
  baseurl_source: declared
  description: WebDriver session lifecycle management
  name: Appium Sessions API
  slug: appium-sessions-api
artifact_total: 83
collections:
- collection_type: open
  name: Appium Server Actions API
  slug: open-appium-actions-api
- collection_type: open
  name: Appium Server Actions Alerts API
  slug: open-appium-alerts-api
- collection_type: open
  name: Appium Server Actions Appium Device API
  slug: open-appium-appium-device-api
- collection_type: open
  name: Appium Server Actions Appium Session API
  slug: open-appium-appium-session-api
- collection_type: open
  name: Appium Server Actions Cookies API
  slug: open-appium-cookies-api
- collection_type: open
  name: Appium Server Actions Elements API
  slug: open-appium-elements-api
- collection_type: open
  name: Appium Server Actions Navigation API
  slug: open-appium-navigation-api
- collection_type: open
  name: Appium Server Actions Screenshots API
  slug: open-appium-screenshots-api
- collection_type: open
  name: Appium Actions Server API
  slug: open-appium-server-api
- collection_type: open
  name: Appium Server Actions Sessions API
  slug: open-appium-sessions-api
common:
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/appium/overview
- group: commercial
  href: https://artifacts.apis.io/appium/plans/appium-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/appium-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/appium/rate-limits/appium-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/appium-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/appium/finops/appium-finops.yml
  title: ''
  type: FinOps
  url: finops/appium-finops.yml
- group: company
  title: ''
  type: Website
  url: https://appium.io
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/appium/appium-inspector/issues
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/appium/.github/blob/master/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/appium/appium-inspector/blob/main/docs/contributing.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/appium/appium-inspector/blob/main/LICENSE
- group: agent
  href: https://artifacts.apis.io/appium/agentic-access/appium-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/appium-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/appium/security/appium-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/appium-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/appium
- group: start
  title: ''
  type: GettingStarted
  url: https://appium.io/docs/en/latest/quickstart/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/appium
- group: docs
  title: ''
  type: Documentation
  url: https://appium.io/docs/en/latest/
- group: operate
  title: ''
  type: Support
  url: https://discuss.appium.io/
- group: operate
  title: ''
  type: Slack
  url: http://appium.slack.com
- group: operate
  title: ''
  type: StackOverflow
  url: https://stackoverflow.com/questions/tagged/appium
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/c/AppiumConf
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/appium/appium/blob/master/CHANGELOG.md
- group: build
  title: Python Client
  type: SDKs
  url: https://github.com/appium/python-client
- group: build
  title: Java Client
  type: SDKs
  url: https://github.com/appium/java-client
- group: build
  title: Ruby Client
  type: SDKs
  url: https://github.com/appium/ruby_lib_core
- group: build
  title: .NET Client
  type: SDKs
  url: https://github.com/appium/dotnet-client
- group: build
  title: MCP Server
  type: Tools
  url: https://github.com/appium/appium-mcp
- group: design
  href: https://artifacts.apis.io/appium/rules/appium-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/appium-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/appium/vocabulary/appium-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/appium-vocabulary.yaml
- group: agent
  title: MCP Server
  type: MCPServer
  url: https://github.com/appium/appium-mcp
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/appium/skills
- group: commercial
  href: https://artifacts.apis.io/appium/terms/appium-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/appium-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/appium/data-license/appium-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/appium-data-license.yml
created: '2024-01-15'
description: Appium is an open-source test automation framework governed by the OpenJS Foundation, designed to facilitate UI automation of many app platforms including mobile (iOS, Android), browser (Chrome, Firefox, Safari), desktop (macOS, Windows), and TV (Roku, tvOS, Android TV). It implements the W3C WebDriver protocol and provides an extensible ecosystem of drivers, clients, and plugins.
examples:
- key_count: 4
  name: Appium Server Action Sequence Example
  slug: appium-server-action-sequence-example
- key_count: 3
  name: Appium Server App Id Request Example
  slug: appium-server-app-id-request-example
- key_count: 7
  name: Appium Server Cookie Example
  slug: appium-server-cookie-example
- key_count: 1
  name: Appium Server Error Response Example
  slug: appium-server-error-response-example
- key_count: 2
  name: Appium Server Find Element Request Example
  slug: appium-server-find-element-request-example
- key_count: 2
  name: Appium Server Session Info Example
  slug: appium-server-session-info-example
features:
- description: Automate iOS, Android, Windows, macOS, web browsers, and TV platforms from a single framework
  name: Multi-Platform Support
- description: Implements the W3C WebDriver protocol for standard, cross-platform automation
  name: WebDriver Protocol
- description: Plugin-based driver system supports any platform through community and official drivers
  name: Extensible Driver Architecture
- description: Official client libraries for Python, Java, JavaScript, Ruby, .NET, and more
  name: Multiple Language Clients
- description: Supports the next-generation WebDriver BiDi bidirectional protocol
  name: WebDriver BiDi Support
- description: Model Context Protocol server for AI-assisted test automation
  name: MCP Server
- description: Visual app inspector for element discovery and XPath/accessibility ID generation
  name: Inspector GUI
finops:
- has_sources: true
  method: generated
  name: Appium Finops
  primary_unit: ''
  service_category: Test Automation / WebDriver
  slug: appium-finops
  template: false
image: https://appium.io/docs/en/latest/assets/images/appium-logo.png
integrations:
- description: Cloud device farm integration for running Appium tests on real devices
  name: BrowserStack
- description: Cloud testing platform with Appium support for real and virtual devices
  name: Sauce Labs
- description: Cloud test execution platform with Appium integration
  name: LambdaTest
- description: Java testing framework commonly used with Appium Java client
  name: TestNG
- description: Python testing framework used with the Appium Python client
  name: pytest
- description: JavaScript test automation framework with built-in Appium support
  name: WebdriverIO
- description: Distributed test execution grid compatible with Appium sessions
  name: Selenium Grid
json_schemas:
- name: ArrayValueResponse
  property_count: 1
  slug: appium-array-value-response
- name: EmptyValueResponse
  property_count: 1
  slug: appium-empty-value-response
- name: ActionSequence
  property_count: 4
  slug: appium-server-action-sequence
- name: AppIdRequest
  property_count: 3
  slug: appium-server-app-id-request
- name: Cookie
  property_count: 7
  slug: appium-server-cookie
- name: ErrorResponse
  property_count: 1
  slug: appium-server-error-response
- name: FindElementRequest
  property_count: 2
  slug: appium-server-find-element-request
- name: SessionInfo
  property_count: 2
  slug: appium-server-session-info
- name: SettingsResponse
  property_count: 1
  slug: appium-settings-response
- name: StringValueResponse
  property_count: 1
  slug: appium-string-value-response
json_structures:
- name: Appium Server Action Sequence Structure
  property_count: 4
  slug: appium-server-action-sequence-structure
- name: Appium Server App Id Request Structure
  property_count: 3
  slug: appium-server-app-id-request-structure
- name: Appium Server Cookie Structure
  property_count: 7
  slug: appium-server-cookie-structure
- name: Appium Server Error Response Structure
  property_count: 1
  slug: appium-server-error-response-structure
- name: Appium Server Find Element Request Structure
  property_count: 2
  slug: appium-server-find-element-request-structure
- name: Appium Server Session Info Structure
  property_count: 2
  slug: appium-server-session-info-structure
jsonld:
- class_count: 7
  name: Appium Server Context
  property_count: 15
  slug: appium-server-context
layout: provider
mcp_servers:
- description: ''
  name: MCP Server
  slug: mcp-server
modified: '2026-09-16'
name: Appium
nav: Providers
network: true
overview: 'Appium is listed with 13 APIs on the [APIs.io](https://apis.io/) network, including Actions API, Alerts API, Device API, and 10 more. Tagged areas include Appium, Android, Cross-Platform, iOS, and Mobile Testing.


  The Appium catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Appium''s developer surface includes getting-started guide, documentation, support, Stack Overflow tag, YouTube channel, changelog, tooling, and 24 more developer resources.'
plans:
- name: Appium Plans Pricing
  plan_count: 1
  slug: appium-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 2
  name: Appium Rate Limits
  slug: appium-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Appium — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: appium-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 71
  extends:
  - spectral:oas
  name: Appium API Rules
  rule_count: 30
  severity_counts:
    error: 10
    hint: 0
    info: 2
    warn: 18
  slug: appium-spectral-rules
score:
  band: thin
  composite: 34.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 15.1
      score: 5.7
      weight: 0.15
    - against: base
      contribution: 3.11
      facet: open_source
      score: 65.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 33.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.85
  coverage:
    artifact_dirs: 21
    catalog_earned: 68.0
    catalog_earned_first_party: 0.0
    catalog_gap: 47.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 27.3
    contract_quality: 29.1
    developer_ergonomics: 56.3
    discoverability: 68.3
    operational_transparency: 23.8
  open_source:
    applies: true
    score: 65.0
  previous_composite: 34.9
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 11
      marker_coverage: 100.0
      total: 11
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/appium/appium-2026-06-20T172316.png
security:
- kind: domain-security
  name: Appium Domain Security
  slug: appium-domain-security
  summary_line: TLSv1.2 · DMARC
skill_count: 10
skills:
- name: appium-troubleshooting
  slug: appium-troubleshooting
- name: environment-setup-android
  slug: environment-setup-android
- name: environment-setup-bundletool
  slug: environment-setup-bundletool
- name: environment-setup-chromium
  slug: environment-setup-chromium
- name: environment-setup-espresso
  slug: environment-setup-espresso
- name: environment-setup-ffmpeg
  slug: environment-setup-ffmpeg
- name: environment-setup-node
  slug: environment-setup-node
- name: environment-setup-uiautomator2
  slug: environment-setup-uiautomator2
- name: environment-setup-xcuitest
  slug: environment-setup-xcuitest
- name: xcuitest-real-device-config
  slug: xcuitest-real-device-config
slug: appium
tags:
- Appium
- Android
- Cross-Platform
- iOS
- Mobile Testing
- Open Source
- OpenJS Foundation
- Test Automation
- WebDriver
- Testing
use_cases:
- description: Automated functional and regression testing of iOS and Android native apps
  name: Mobile App Testing
- description: Single test codebase targeting multiple platforms and devices
  name: Cross-Platform Test Suites
- description: Running automated mobile tests in continuous integration pipelines
  name: CI/CD Integration
- description: Browser automation on mobile and desktop via WebDriver
  name: Web Automation
- description: Using the MCP server to enable AI agents to drive test execution
  name: AI-Assisted Testing
website: https://appium.io
---
