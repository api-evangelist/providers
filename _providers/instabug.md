---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Instabug (Luciq) Agentic Access
  operation_count: 10
  slug: instabug-agentic-access
  summary_line: 10 operations
api_count: 1
apis:
- description: Enterprise-only REST API for exporting App Health metrics (crash-free sessions, cold/hot app launches, OOMs, ANRs) for ingest into Grafana, Datadog, or internal dashboards. Authentication and endpoint
  name: Luciq App Health Metrics Export API
  slug: export-api
- description: Outbound HTTP POST webhooks deliver Bugs, Crashes, and APM events to a customer-configured callback URL. Requests are signed with HMAC-SHA256 using a per-webhook secret and delivered with the x-ibg-si
  name: Luciq Webhooks
  slug: webhooks
- description: Native iOS SDK distributed via CocoaPods and Swift Package Manager covering bug reporting, crash reporting, APM (app launch, network, screen rendering, screen loading, flows), session replay, in-app s
  name: Luciq iOS SDK (formerly Instabug-iOS)
  slug: ios-sdk
- description: Native Android SDK covering bug reporting, crash reporting (including ANR capture and deobfuscation), APM (app launch, network, screen rendering, screen loading, execution traces, flows, custom spans)
  name: Luciq Android SDK (formerly Instabug-Android)
  slug: android-sdk
- description: React Native plugin wrapping the native iOS and Android Luciq SDKs. Adds Expo integration, CodePush / Over-The-Air update support, plus bug reporting, crash reporting, APM, session replay, surveys, in
  name: Luciq React Native SDK (formerly Instabug-React-Native)
  slug: react-native-sdk
- description: Flutter plugin wrapping the native iOS and Android Luciq SDKs to deliver bug reporting, crash reporting (with crash-free sessions), APM (app launch, network, screen loading, UI hangs, flows, custom sp
  name: Luciq Flutter SDK (formerly Instabug-Flutter)
  slug: flutter-sdk
- description: Kotlin Multiplatform SDK that ships the Luciq mobile observability surface (bug reporting, crash reporting, APM with Ktor network logging, session replay, surveys, in-app replies, feature requests, cu
  name: Luciq Kotlin Multiplatform SDK
  slug: kmp-sdk
- baseURL: https://api.luciq.ai/api/mcp
  baseurl_source: declared
  description: Inspect grouped UI freeze (hang) events for a Luciq application, filterable by date, status, app version, device, OS, and current view.
  name: Instabug (Luciq) App Hangs API
  phrasing_intents:
  - id: listAppHangs
    intent: List UI freeze events for an app
    question: How do I see the UI freezes reported for my app?
  phrasing_ops: 1
  slug: instabug-app-hangs-api
- baseURL: https://api.luciq.ai/api/mcp
  baseurl_source: declared
  description: Enumerate the mobile applications accessible to the authenticated account. Applications are the root scoping primitive for every other MCP tool in this surface.
  name: Instabug (Luciq) Applications API
  phrasing_intents:
  - id: listApplications
    intent: List applications accessible to my account
    question: Which mobile applications does Instabug have data for under my account?
  phrasing_ops: 1
  slug: instabug-applications-api
- baseURL: https://api.luciq.ai/api/mcp
  baseurl_source: declared
  description: Read user-reported bugs submitted via the Luciq SDK report flow, filterable by status, priority, and app version, with full detail including logs, user data, and device metadata for reproduction.
  name: Instabug (Luciq) Bugs API
  phrasing_intents:
  - id: listBugs
    intent: List user-reported bugs
    question: Which bugs have users reported in my app?
  - id: getBugDetails
    intent: Get a bug's logs and device details
    question: How do I reproduce a specific bug?
  phrasing_ops: 2
  slug: instabug-bugs-api
- baseURL: https://api.luciq.ai/api/mcp
  baseurl_source: declared
  description: Inspect grouped crashes for a Luciq application, including occurrence frequency, affected users, root cause hints, and aggregation patterns by device, OS, app version, view, app status, and experiment
  name: Instabug (Luciq) Crashes API
  phrasing_intents:
  - id: listCrashes
    intent: List crash groups for an app
    question: Which crashes are most frequent in my app?
  - id: getCrashDetails
    intent: Get details of one crash
    question: What stack trace and severity does a specific crash have?
  - id: getCrashPatterns
    intent: Group crashes by device, OS or app version
    question: Which devices or OS versions concentrate a crash?
  phrasing_ops: 3
  slug: instabug-crashes-api
- baseURL: https://api.luciq.ai/api/mcp
  baseurl_source: declared
  description: 'Drill down from a crash group into individual occurrence ULIDs and the full per-occurrence context: device, OS, memory, storage, app status, user identity, and log URLs.'
  name: Instabug (Luciq) Occurrences API
  phrasing_intents:
  - id: listOccurrenceTokens
    intent: List crash occurrence tokens for a crash
    question: How do I get the individual occurrence ULIDs for a crash so I can drill into user sessions?
  - id: getOccurrenceDetails
    intent: Get the context of one crash occurrence
    question: What device, OS and memory did a specific crash happen on?
  phrasing_ops: 2
  slug: instabug-occurrences-api
- baseURL: https://api.luciq.ai/api/mcp
  baseurl_source: declared
  description: Read app store, native-prompt, and custom-prompt reviews captured through the Luciq SDK, with filters for rating, version, country, device, prompt type, and OS.
  name: Instabug (Luciq) Reviews API
  phrasing_intents:
  - id: listReviews
    intent: List app reviews from the store
    question: What store reviews has my app received?
  phrasing_ops: 1
  slug: instabug-reviews-api
artifact_total: 71
asyncapis:
- description: Luciq (formerly Instabug) webhooks deliver real-time notifications about bug reports, crash reports, and APM events to a configured callback URL via HTTP POST. The webhook integration is configured pe
  name: Luciq Webhook Events
  slug: instabug-webhooks-asyncapi
collections:
- collection_type: open
  name: Luciq MCP Server App Hangs API
  slug: open-instabug-app-hangs-api
- collection_type: open
  name: Luciq MCP Server App Hangs Applications API
  slug: open-instabug-applications-api
- collection_type: open
  name: Luciq MCP Server App Hangs Bugs API
  slug: open-instabug-bugs-api
- collection_type: open
  name: Luciq MCP Server App Hangs Crashes API
  slug: open-instabug-crashes-api
- collection_type: open
  name: Luciq MCP Server
  slug: open-instabug-mcp-server
- collection_type: open
  name: Luciq MCP Server App Hangs Occurrences API
  slug: open-instabug-occurrences-api
common:
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/instabug-luciq/overview
- group: other
  href: https://artifacts.apis.io/instabug/capabilities/instabug-capability-edges.yml
  title: Instabug (Luciq) Business Capability Map
  type: CapabilityMap
  url: capabilities/instabug-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.luciq.ai/
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/Instabug/Instabug-iOS/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/Instabug/Instabug-iOS/releases
- group: agent
  href: https://artifacts.apis.io/instabug/agentic-access/instabug-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/instabug-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/instabug/security/instabug-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/instabug-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/instabug/authentication/instabug-authentication.yml
  title: ''
  type: Authentication
  url: authentication/instabug-authentication.yml
- group: auth
  href: https://artifacts.apis.io/instabug/scopes/instabug-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/instabug-scopes.yml
- group: start
  title: ''
  type: Portal
  url: https://luciq.ai
- group: start
  title: ''
  type: Login
  url: https://dashboard.luciq.ai/login
- group: docs
  title: ''
  type: Documentation
  url: https://docs.luciq.ai/
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.luciq.ai/
- group: commercial
  title: ''
  type: Pricing
  url: https://luciq.ai/pricing
- group: build
  title: ''
  type: Integrations
  url: https://luciq.ai/integrations
- group: other
  title: ''
  type: Platforms
  url: https://luciq.ai/platforms
- group: operate
  title: ''
  type: MigrationHub
  url: https://docs.luciq.ai/getting-started/luciq-migration-hub
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.luciq.ai/changelog/readme
- group: company
  title: ''
  type: Blog
  url: https://luciq.ai/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Instabug
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/instabug
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/Instabug
- group: other
  title: ''
  type: Sitemap
  url: https://docs.luciq.ai/sitemap.md
- group: agent
  title: ''
  type: LLMsFullText
  url: https://docs.luciq.ai/llms-full.txt
- group: auth
  title: ''
  type: SecuritySOC2
  url: https://luciq.ai/pricing
- group: other
  title: ''
  type: SubProcessors
  url: https://docs.luciq.ai/organization-settings/others/sub-processors
- group: auth
  title: ''
  type: GDPR
  url: https://docs.luciq.ai/organization-settings/gdpr
- group: other
  title: ''
  type: AuditNotes
  url: https://docs.luciq.ai/organization-settings/audit-notes
- group: other
  title: ''
  type: SSO
  url: https://docs.luciq.ai/organization-settings/user-management/sso-using-saml
- group: other
  title: ''
  type: SCIM
  url: https://docs.luciq.ai/organization-settings/user-management/scim-provisioning
- group: commercial
  href: https://artifacts.apis.io/instabug/plans/instabug-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/instabug-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/instabug/rate-limits/instabug-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/instabug-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/instabug/finops/instabug-finops.yml
  title: ''
  type: FinOps
  url: finops/instabug-finops.yml
- group: docs
  href: https://artifacts.apis.io/instabug/json-schema/instabug-application-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/instabug-application-schema.json
- group: docs
  href: https://artifacts.apis.io/instabug/json-schema/instabug-crash-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/instabug-crash-schema.json
- group: docs
  href: https://artifacts.apis.io/instabug/json-schema/instabug-occurrence-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/instabug-occurrence-schema.json
- group: docs
  href: https://artifacts.apis.io/instabug/json-schema/instabug-bug-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/instabug-bug-schema.json
- group: docs
  href: https://artifacts.apis.io/instabug/json-schema/instabug-review-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/instabug-review-schema.json
- group: docs
  href: https://artifacts.apis.io/instabug/json-schema/instabug-app-hang-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/instabug-app-hang-schema.json
- group: docs
  href: https://artifacts.apis.io/instabug/json-schema/instabug-webhook-payload-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/instabug-webhook-payload-schema.json
- group: design
  href: https://artifacts.apis.io/instabug/json-structure/instabug-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/instabug-structure.json
- group: design
  href: https://artifacts.apis.io/instabug/json-ld/instabug-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/instabug-context.jsonld
- group: design
  href: https://artifacts.apis.io/instabug/vocabulary/instabug-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/instabug-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/instabug/rules/instabug-rules.yml
  title: ''
  type: SpectralRules
  url: rules/instabug-rules.yml
- group: other
  title: ''
  type: Branding
  url: ''
- group: other
  title: ''
  type: Customers
  url: ''
- group: agent
  title: ''
  type: MCPCapability
  url: ''
- group: build
  title: ''
  type: GitHubOrganizationProfile
  url: ''
- group: commercial
  title: ''
  type: BillingModel
  url: ''
- group: other
  href: https://artifacts.apis.io/instabug/privacy/instabug-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/instabug-privacy-policy.yml
created: '2026-05-23'
description: Instabug — now rebranded as Luciq — is an agentic mobile observability platform covering bug reporting, crash reporting, application performance monitoring, session replay, surveys, feature flags, rollout management, and AI agents (Detect, Resolve, Release). Public agent-facing surface is the Luciq MCP Server at api.luciq.ai/api/mcp; data export, webhooks, and per-platform SDKs (iOS, Android, React Native, Flutter, KMP) round out the API footprint.
examples:
- key_count: 2
  name: Instabug (Luciq) Get Occurrence Details Example
  slug: instabug-get-occurrence-details-example
- key_count: 2
  name: Instabug (Luciq) List Applications Example
  slug: instabug-list-applications-example
- key_count: 2
  name: Instabug (Luciq) List Bugs Example
  slug: instabug-list-bugs-example
- key_count: 2
  name: Instabug (Luciq) List Crashes Example
  slug: instabug-list-crashes-example
- key_count: 2
  name: Instabug (Luciq) List Reviews Example
  slug: instabug-list-reviews-example
- key_count: 2
  name: Instabug (Luciq) Webhook Crash Example
  slug: instabug-webhook-crash-example
features:
- 'Observability pillar: crash detection, UI glitches, session replay, user feedback'
- 'Intelligence pillar: automated prioritization, business-impact scoring, frustration-free sessions'
- 'Resolution pillar: SmartResolve, root cause analysis, AI Debugging Assistant, automated pull requests'
- 'Prevention pillar: real-time alerts, release management, feature flags, PR review by Release Agent'
- 'AI agents: Detect Agent, Resolve Agent, Release Agent'
- 'Agent Skills: luciq-debug, luciq-setup, luciq-migrate'
- Luciq MCP Server with 10 tools across applications, crashes, occurrences, app hangs, bugs, reviews
- SDKs across iOS, Android, React Native, Flutter, KMP (5 platforms)
- 'Legacy SDKs: Cordova, Swift Package Manager standalone'
- 30+ third-party integrations (Jira, Slack, GitHub, PagerDuty, Datadog, Grafana, LaunchDarkly, etc.)
- Webhooks with HMAC-SHA256 signing for Bugs, Crashes, APM events
- 'Pricing model: priced on Daily Active Users (DAU) and Seats, not logs/sessions/traces'
- 'Per DAU entitlement: 180 sessions/month'
- Unlimited apps per account; unlimited integrations
- SOC 2 Type II, SAML SSO, OAuth SSO, SCIM provisioning, RBAC, regional data pinning
- 'Retention: Crash 180d, Bug 365d, APM 8w, Session Replay 4w, Surveys 365d'
- 100 Observer seats included on Enterprise plans
finops:
- has_sources: true
  method: derived
  name: Instabug (Luciq) Finops
  primary_unit: ''
  service_category: ''
  slug: instabug-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/instabug.png
integrations:
- 'Project Management: Jira, Trello, Asana, ClickUp, Basecamp (v2 & v3), Shortcut, Pivotal Tracker, Teamwork Projects, Manuscript, Microsoft Azure DevOps, Phabricator'
- 'Notifications: Slack, Microsoft Teams'
- 'Incident Management: PagerDuty, Opsgenie'
- 'Customer Service: Zendesk, ServiceNow, Freshdesk, FrontApp'
- 'Source Control: GitHub, GitLab'
- 'SSO: Okta, OneLogin, Google Cloud Identity, SAML, OAuth'
- 'Observability: New Relic, Instana, Grafana, Datadog, Dynatrace'
- 'Feature Flags: LaunchDarkly'
- 'Other: Webhooks, Zapier, GitHub Marketplace, AWS Marketplace, Jira Marketplace'
json_schemas:
- name: Luciq App Hang
  property_count: 10
  slug: instabug-app-hang
- name: Luciq Application
  property_count: 4
  slug: instabug-application
- name: Luciq Bug Report
  property_count: 13
  slug: instabug-bug
- name: Luciq Crash
  property_count: 13
  slug: instabug-crash
- name: Luciq Crash Occurrence
  property_count: 12
  slug: instabug-occurrence
- name: Luciq App Review
  property_count: 10
  slug: instabug-review
- name: Luciq Webhook Payload
  property_count: 0
  slug: instabug-webhook-payload
json_structures:
- name: Instabug (Luciq) Structure
  property_count: 0
  slug: instabug-structure
jsonld:
- class_count: 0
  name: Instabug Context
  property_count: 7
  slug: instabug-context
layout: provider
modified: '2026-05-23'
name: Instabug (Luciq)
nav: Providers
network: true
overview: 'Instabug (Luciq) publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Luciq Webhooks, App Hangs API, Applications API, and 10 more. Tagged areas include AI Agents, APM, Application Performance Monitoring, Bug Reporting, and Crash Reporting.


  The Instabug (Luciq) catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 3 Spectral governance rulesets.


  Instabug (Luciq)''s developer surface includes authentication, developer portal, documentation, pricing, changelog, engineering blog, and 39 more developer resources.'
plans:
- name: Instabug (Luciq) Plans Pricing
  plan_count: 2
  slug: instabug-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 7
  name: Instabug (Luciq) Rate Limits
  slug: instabug-rate-limits
rules:
- authorship: generated
  effective_rule_count: 33
  extends:
  - spectral:asyncapi
  name: Instabug (Luciq) — asyncapi rules
  rule_count: 6
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 5
  slug: instabug-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Instabug (Luciq) — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: instabug-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 50
  extends:
  - spectral:oas
  name: Instabug (Luciq) API Rules
  rule_count: 9
  severity_counts:
    error: 5
    hint: 0
    info: 0
    warn: 4
  slug: instabug-rules
scopes:
- name: Instabug (Luciq) Scopes
  scope_count: 1
  slug: instabug-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: developing
  composite: 46.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.16
      facet: regulatory
      mean: 15.1
      score: 22.8
      weight: 0.15
    base: 45.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.31
  coverage:
    artifact_dirs: 29
    catalog_earned: 54.0
    catalog_earned_first_party: 8.0
    catalog_gap: 61.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 27.3
    contract_quality: 58.0
    developer_ergonomics: 50.0
    discoverability: 58.9
    operational_transparency: 26.2
  previous_composite: 46.3
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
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
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/instabug/instabug-2026-06-20T183406.png
security:
- kind: authentication
  name: Instabug (Luciq) Authentication
  slug: instabug-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Instabug (Luciq) Domain Security
  slug: instabug-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: instabug
tags:
- AI Agents
- APM
- Application Performance Monitoring
- Bug Reporting
- Crash Reporting
- MCP
- Mobile
- Mobile Observability
- Observability
- Session Replay
website: https://www.luciq.ai/
---
