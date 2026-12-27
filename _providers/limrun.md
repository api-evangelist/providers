---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - security
  - sandbox
  - '{''url'': ''https://lim.run'', ''status'': 301, ''note'': ''declared website redirects to https://limrun.com/ — a different registrable domain (lim.run -> limrun.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: full
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    oss_license_coverage: full
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 52.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 11
  human_in_the_loop: 0
  name: Limrun Agentic Access
  operation_count: 26
  slug: limrun-agentic-access
  summary_line: 26 operations · 11 acting
api_count: 1
apis:
- baseURL: https://api.limrun.com
  baseurl_source: declared
  description: The Analytics API from Limrun — 3 operation(s) for analytics.
  name: Limrun Analytics API
  slug: limrun-analytics-api
- baseURL: https://api.limrun.com
  baseurl_source: declared
  description: The Android Instances API from Limrun — 2 operation(s) for android instances.
  name: Limrun Android Instances API
  slug: limrun-android-instances-api
- baseURL: https://api.limrun.com
  baseurl_source: declared
  description: The Assets API from Limrun — 2 operation(s) for assets.
  name: Limrun Assets API
  slug: limrun-assets-api
- baseURL: https://api.limrun.com
  baseurl_source: declared
  description: The Downloads API from Limrun — 1 operation(s) for downloads.
  name: Limrun Downloads API
  slug: limrun-downloads-api
- baseURL: https://api.limrun.com
  baseurl_source: declared
  description: The Gradle Instances API from Limrun — 2 operation(s) for gradle instances.
  name: Limrun Gradle Instances API
  slug: limrun-gradle-instances-api
- baseURL: https://api.limrun.com
  baseurl_source: declared
  description: The Ios Instances API from Limrun — 2 operation(s) for ios instances.
  name: Limrun Ios Instances API
  slug: limrun-ios-instances-api
- baseURL: https://api.limrun.com
  baseurl_source: declared
  description: The Xcode Instances API from Limrun — 4 operation(s) for xcode instances.
  name: Limrun Xcode Instances API
  slug: limrun-xcode-instances-api
artifact_total: 26
collections:
- collection_type: open
  name: Limrun Analytics API
  slug: open-limrun-analytics-api
- collection_type: open
  name: Limrun Analytics Android Instances API
  slug: open-limrun-android-instances-api
- collection_type: open
  name: Limrun Analytics Assets API
  slug: open-limrun-assets-api
- collection_type: open
  name: Limrun Analytics Downloads API
  slug: open-limrun-downloads-api
- collection_type: open
  name: Limrun Analytics Gradle Instances API
  slug: open-limrun-gradle-instances-api
- collection_type: open
  name: Limrun Analytics Ios Instances API
  slug: open-limrun-ios-instances-api
- collection_type: open
  name: Limrun Analytics Xcode Instances API
  slug: open-limrun-xcode-instances-api
common:
- group: other
  href: https://artifacts.apis.io/limrun/overlays/limrun-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/limrun-api-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://lim.run
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.limrun.com/docs
- group: docs
  title: ''
  type: Documentation
  url: https://docs.limrun.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://docs.limrun.com/docs/reference/sdk
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.limrun.com/docs/quickstart
- group: start
  title: ''
  type: SignUp
  url: https://console.limrun.com
- group: start
  title: ''
  type: Console
  url: https://console.limrun.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/limrun-inc
- group: operate
  title: ''
  type: StatusPage
  url: https://status.limrun.com
- group: operate
  title: ''
  type: Support
  url: mailto:contact@limrun.com
- group: agent
  href: https://artifacts.apis.io/limrun/llms/limrun-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/limrun-llms.txt
- group: build
  href: https://artifacts.apis.io/limrun/packages/limrun-packages.yml
  title: ''
  type: Packages
  url: packages/limrun-packages.yml
- group: build
  href: https://artifacts.apis.io/limrun/packages/limrun-packages.yml
  title: ''
  type: SDKs
  url: packages/limrun-packages.yml
- group: build
  href: https://artifacts.apis.io/limrun/cli/limrun-cli.yml
  title: ''
  type: CLI
  url: cli/limrun-cli.yml
- group: design
  href: https://artifacts.apis.io/limrun/components/limrun-components.yml
  title: ''
  type: Components
  url: components/limrun-components.yml
- group: agent
  href: https://artifacts.apis.io/limrun/mcp/limrun-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/limrun-mcp.yml
- group: agent
  href: https://artifacts.apis.io/limrun/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/limrun/authentication/limrun-authentication.yml
  title: ''
  type: Authentication
  url: authentication/limrun-authentication.yml
- group: auth
  href: https://artifacts.apis.io/limrun/scopes/limrun-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/limrun-scopes.yml
- group: agent
  href: https://artifacts.apis.io/limrun/well-known/limrun-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/limrun-well-known.yml
- group: design
  href: https://artifacts.apis.io/limrun/conventions/limrun-conventions.yml
  title: ''
  type: Conventions
  url: conventions/limrun-conventions.yml
- group: design
  href: https://artifacts.apis.io/limrun/conventions/limrun-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/limrun-conventions.yml
- group: design
  href: https://artifacts.apis.io/limrun/errors/limrun-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/limrun-problem-types.yml
- group: design
  href: https://artifacts.apis.io/limrun/lifecycle/limrun-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/limrun-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/limrun/changelog/limrun-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/limrun-changelog.yml
- group: design
  href: https://artifacts.apis.io/limrun/conformance/limrun-conformance.yml
  title: ''
  type: Conformance
  url: conformance/limrun-conformance.yml
- group: design
  href: https://artifacts.apis.io/limrun/data-model/limrun-data-model.yml
  title: ''
  type: DataModel
  url: data-model/limrun-data-model.yml
- group: start
  href: https://artifacts.apis.io/limrun/sandbox/limrun-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/limrun-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/limrun/security/limrun-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/limrun-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/limrun/security/limrun-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/limrun-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://github.com/limrun-inc/typescript-sdk/blob/main/SECURITY.md
- group: agent
  href: https://artifacts.apis.io/limrun/agentic-access/limrun-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/limrun-agentic-access.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/limrun-inc/skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/limrun-inc/ios-bazel-template
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://lim.run/.well-known/agent-skills/index.json
created: '2026-07-17'
description: 'Limrun (Limrun, Inc.) is a Y Combinator-backed cloud infrastructure company for mobile development, built so cloud coding agents and Linux CI runners can build, run, and test iOS and Android apps without a Mac. Limrun exposes three composable cloud services behind one REST control plane at api.limrun.com: iOS simulators running on real Macs (streamable in a browser and drivable programmatically through taps, screenshots, accessibility element trees, video recording, and app lifecycle), remote Xcode and Bazel build sandboxes that accept synced sources and run xcodebuild or remote build execution, and accelerated Android emulators reachable over an ADB tunnel by Android Studio, Appium, or scrcpy. Gradle build sandboxes and a managed Asset Storage service for .apk and .app build artifacts round out the platform. Every instance is created through the control plane with an org API key and returns its own per-instance token, data-plane URLs, a signed browser stream URL, and its own
  Model Context Protocol server, which makes Limrun one of the few providers shipping a per-instance MCP endpoint alongside first-party Agent Skills for coding agents.'
image: https://lim.run/logo-inner-filled-no-border.svg
layout: provider
mcp_servers:
- description: Limrun ships a per-instance MCP server rather than one shared endpoint. Every iOS and Android instance exposes its own Model Context Protocol HTTP endpoint at status.mcpUrl once the instance reaches t
  name: Limrun MCP Server
  slug: limrun-instance
modified: '2026-07-19'
name: Limrun
nav: Providers
network: true
overview: 'Limrun publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Analytics API, Android Instances API, Assets API, and 4 more. Tagged areas include Company, Mobile, iOS, Android, and Simulator.


  The Limrun catalog on APIs.io includes 1 Spectral governance ruleset.


  Limrun''s developer surface includes documentation, API reference, getting-started guide, signup flow, developer console, support, CLI, and 29 more developer resources.'
random_paper: 23
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: Limrun API Rules
  rule_count: 40
  severity_counts:
    error: 34
    hint: 0
    info: 2
    warn: 4
  slug: limrun-rules
scopes:
- name: Limrun Scopes
  scope_count: 1
  slug: limrun-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: developing
  composite: 41.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.65
      facet: regulatory
      mean: 15.1
      score: 32.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 39.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.61
  coverage:
    artifact_dirs: 34
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 38.8
    developer_ergonomics: 76.7
    discoverability: 71.7
    operational_transparency: 40.5
  previous_composite: 41.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/limrun/limrun-2026-07-25T225212.png
security:
- kind: authentication
  name: Limrun Authentication
  slug: limrun-authentication
  summary_line: http/oauth2/openIdConnect · 5 schemes
- kind: domain-security
  name: Limrun Domain Security
  slug: limrun-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Limrun Vulnerability Disclosure
  slug: limrun-vulnerability-disclosure
  summary_line: Hackerone · contact published
skill_count: 5
skills:
- name: limrun-detox-testing
  slug: limrun-detox-testing
  url: https://artifacts.apis.io/limrun/skills/limrun-detox-testing.md
- name: limrun-expo-development
  slug: limrun-expo-development
  url: https://artifacts.apis.io/limrun/skills/limrun-expo-development.md
- name: limrun-ios-simulator
  slug: limrun-ios-simulator
  url: https://artifacts.apis.io/limrun/skills/limrun-ios-simulator.md
- name: limrun-xcode-bazel
  slug: limrun-xcode-bazel
  url: https://artifacts.apis.io/limrun/skills/limrun-xcode-bazel.md
- name: limrun-xcode
  slug: limrun-xcode
  url: https://artifacts.apis.io/limrun/skills/limrun-xcode.md
slug: limrun
tags:
- Company
- Mobile
- iOS
- Android
- Simulator
- Emulators
- Cloud Infrastructure
- Continuous Integration
- Developer Tools
- Testing
- Agents
- MCP
- Sandbox
- Xcode
website: https://lim.run
---
