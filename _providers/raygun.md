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
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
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
    pagination_ratio: paginated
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
  score: 33.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 44
  human_in_the_loop: 2
  name: Raygun Agentic Access
  operation_count: 104
  slug: raygun-agentic-access
  summary_line: 104 operations · 44 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.raygun.com/v3
  baseurl_source: spec
  description: List, retrieve, and regenerate API keys for applications under your Raygun organization. Applications are the root resource — each owns its own error groups, deployments, source maps, sessions, pages,
  name: Raygun Applications API
  phrasing_intents:
  - id: list-applications
    intent: List my applications
    question: Which applications can my API token access?
  - id: get-application-by-identifier
    intent: Get an application by identifier
    question: How do I look up an application using its identifier?
  - id: get-application-by-apikey
    intent: Find the application for an API key
    question: Which application is tied to a given API key?
  - id: regenerate-application-api-key
    intent: Regenerate an application's API key
    question: How do I rotate the API key for an application?
  phrasing_ops: 4
  slug: raygun-applications-api
- baseURL: https://api.raygun.com/v3
  baseurl_source: spec
  description: Triage error groups and instances — list, get, resolve, activate, ignore, permanently ignore, and comment on grouped errors. Drill into individual error instances with full stack-trace, environment, r
  name: Raygun Errors API
  phrasing_intents:
  - id: list-error-groups
    intent: List error groups for an application
    question: Which error groups have been reported in my application?
  - id: list-error-groups-from-latest-deployment
    intent: List error groups from the latest deployment
    question: What errors were introduced in my application's most recent deployment?
  - id: list-error-groups-from-deployment
    intent: List error groups from a specific deployment
    question: Which errors were reported during a particular deployment of my application?
  - id: get-error-group
    intent: Get an error group
    question: What details are stored for one error group?
  - id: error-group-resolve
    intent: Mark an error group as resolved
    question: How do I mark an error group as resolved after fixing it?
  - id: error-group-activate
    intent: Reactivate an ignored error group
    question: Can I bring back an error group I previously ignored?
  - id: error-group-ignore
    intent: Ignore an error group temporarily
    question: Can I temporarily ignore an error group without permanently hiding it?
  - id: error-group-permanently-ignore
    intent: Permanently ignore an error group
    question: How do I permanently hide an error group so it stops counting toward my quota?
  phrasing_ops: 12
  slug: raygun-errors-api
- baseURL: https://api.raygun.com/v3
  baseurl_source: spec
  description: Record release markers and correlate them with error groups. Supports SCM integration (GitHub, GitLab, Bitbucket, Azure DevOps), commit reprocessing, latest-deploy lookup, and the api-key shortcut var
  name: Raygun Deployments API
  phrasing_intents:
  - id: list-deployments
    intent: List deployments for an application
    question: What deployments have been made to my application?
  - id: create-deployment
    intent: Deploy a new version to an application
    question: How do I record a new deployment for an application?
  - id: get-latest-deployment
    intent: Get the latest deployment of an application
    question: What was the most recent deployment of my application?
  - id: get-deployment
    intent: Get a deployment by identifier
    question: How do I look up one deployment by its identifier?
  - id: delete-deployment
    intent: Delete a deployment
    question: How do I delete a deployment?
  - id: update-deployment
    intent: Update a deployment's details
    question: Can I change the comment on a deployment?
  - id: list-error-groups-from-latest-deployment
    intent: List error groups from the latest deployment
    question: Which errors were introduced by the latest deployment?
  - id: list-error-groups-from-deployment
    intent: List error groups from a deployment
    question: What errors were introduced by a specific deployment?
  phrasing_ops: 10
  slug: raygun-deployments-api
- baseURL: https://api.raygun.com/v3
  baseurl_source: spec
  description: Upload, list, retrieve, update, and delete JavaScript source maps for symbolicating minified front-end stack traces in Crash Reporting and RUM error data.
  name: Raygun Source Maps API
  phrasing_intents:
  - id: source-map-uri
    intent: Change a source map's URI
    question: How do I point an existing source map at a different JavaScript file URI?
  - id: delete-source-map
    intent: Delete one source map
    question: How do I remove a single source map from an application?
  - id: source-map
    intent: Get one source map
    question: How do I look up a single uploaded source map by its identifier?
  - id: list-source-maps
    intent: List an application's source maps
    question: Which source maps have I uploaded for an application?
  - id: upload-source-map
    intent: Upload a source map
    question: How do I upload a JavaScript source map so Raygun can de-minify errors?
  - id: delete-all-source-maps
    intent: Delete all source maps for an app
    question: How do I clear every source map from an application?
  phrasing_ops: 6
  slug: raygun-source-maps-api
- baseURL: https://api.raygun.com/v3
  baseurl_source: spec
  description: List and retrieve Real User Monitoring sessions captured for an application. Each session contains page views, custom timings, and the errors a user experienced during that browsing period.
  name: Raygun Sessions API
  phrasing_intents:
  - id: list-sessions
    intent: List sessions for an application
    question: How do I see all the sessions recorded for my application?
  - id: get-session-by-identifier
    intent: Get a session by identifier
    question: Can I fetch one session by its identifier?
  phrasing_ops: 2
  slug: raygun-sessions-api
- baseURL: https://api.raygun.com/v3
  baseurl_source: spec
  description: List and retrieve monitored pages for an application — the per-URL aggregation surface for RUM timing, Core Web Vitals, and page-level error rates.
  name: Raygun Pages API
  phrasing_intents:
  - id: list-pages
    intent: List pages in an application
    question: Which pages are published in my application?
  - id: get-page
    intent: Get one page in an application
    question: How do I fetch a single page by its identifier?
  phrasing_ops: 2
  slug: raygun-pages-api
- baseURL: https://api.raygun.com/v3
  baseurl_source: spec
  description: List and retrieve customer (end-user) records associated with sessions and error instances. Supports both identified and anonymous user records.
  name: Raygun Customers API
  phrasing_intents:
  - id: list-customers
    intent: List customers of an application
    question: Which users have been recorded as customers in my application?
  - id: get-customer-by-identifier
    intent: Get a customer by identifier
    question: How do I look up one customer's details by their identifier?
  phrasing_ops: 2
  slug: raygun-customers-api
- baseURL: https://api.raygun.com/v3
  baseurl_source: spec
  description: Query time-series and histogram metrics for page performance and error rates with flexible bucket, range, and filter parameters. Powers custom dashboards and external observability exports.
  name: Raygun Metrics API
  phrasing_intents:
  - id: metrics-pages-time-series
    intent: Get time-series metrics for pages
    question: How has my page load time changed over a date range?
  - id: metrics-pages-histogram
    intent: Get histogram metrics for pages
    question: Can I see how page metrics are distributed across buckets?
  - id: metrics-errors-time-series
    intent: Get time-series metrics for errors
    question: How do error counts trend over time for my app?
  phrasing_ops: 3
  slug: raygun-metrics-api
- baseURL: https://api.raygun.com/v3
  baseurl_source: spec
  description: Upload and manage Flutter debug-symbol artifacts so Raygun can symbolicate native crashes from Flutter mobile applications across iOS and Android builds.
  name: Raygun Flutter Symbols API
  phrasing_intents:
  - id: list-flutter-symbols
    intent: List Flutter symbols for an app
    question: Which Flutter symbols are uploaded to my application?
  - id: upload-flutter-symbol
    intent: Upload a Flutter symbol file
    question: How do I upload a Flutter .dSYM file for symbolication?
  - id: get-flutter-symbol
    intent: Get a Flutter symbol by identifier
    question: What version and upload date does a particular Flutter symbol have?
  - id: delete-flutter-symbol
    intent: Delete a Flutter symbol
    question: Can I remove a Flutter symbol I uploaded by mistake?
  - id: get-flutter-symbol-content
    intent: Download a Flutter symbol file
    question: How do I download the actual .dSYM file of a Flutter symbol?
  phrasing_ops: 5
  slug: raygun-flutter-symbols-api
- baseURL: https://api.raygun.com/v3
  baseurl_source: spec
  description: List and retrieve teams in your Raygun organization. Teams group members and grant shared access to a curated set of applications.
  name: Raygun Teams API
  phrasing_intents:
  - id: list-teams
    intent: List teams in a plan
    question: Which teams exist in my Raygun plan?
  - id: get-team-by-identifier
    intent: Get a team by identifier
    question: How do I look up one team's details from its identifier?
  phrasing_ops: 2
  slug: raygun-teams-api
- baseURL: https://api.raygun.com/v3
  baseurl_source: spec
  description: Send, list, retrieve, and revoke organization-member invitations. Used to programmatically onboard and offboard users from your Raygun account.
  name: Raygun Invitations API
  phrasing_intents:
  - id: list-invitations
    intent: List user invitations
    question: Which invitations have been sent to users?
  - id: send-invitation
    intent: Invite a user to the product
    question: How do I invite a teammate to our product?
  - id: get-invitation-by-identifier
    intent: Get an invitation
    question: What are the details of a specific invitation?
  - id: revoke-invitation
    intent: Revoke an invitation
    question: How do I cancel an invitation that was sent by mistake?
  phrasing_ops: 4
  slug: raygun-invitations-api
- baseURL: https://api.raygun.com/v3
  baseurl_source: spec
  description: List the available Raygun subscription plans so dashboards and automations can inspect entitlement levels and current allotments per product.
  name: Raygun Plans API
  phrasing_intents:
  - id: list-plans
    intent: List billing plans
    question: Which billing plans can I subscribe to?
  phrasing_ops: 1
  slug: raygun-plans-api
- description: POST /entries ingestion endpoint at api.raygun.com used by all language SDKs and providers to submit crash payloads. X-ApiKey authenticated; 128 KB payload ceiling; 202 on accept, 400/403/413/429 on e
  name: Raygun Crash Reporting Ingestion API
  slug: raygun-crash-reporting-ingestion-api
- description: Outbound webhook surface that POSTs JSON events to a customer-configured HTTPS endpoint when error notifications fire (NewErrorOccurred, ErrorReoccurred for regression detection, and the 1/5/10/30/60-
  name: Raygun Outbound Webhooks
  slug: raygun-webhooks-api
- description: Legacy enterprise-only Real User Monitoring read API at api.raygun.com/api/v1/pulse. Uses a Client ID/Secret-issued X-SessionKey with 15-minute TTL. Default rate limit 50 calls/day/application. Most n
  name: Raygun Pulse RUM API (Legacy)
  slug: raygun-pulse-rum-api
arazzos:
- description: Record a deployment for an application and confirm it was created.
  name: Raygun Create and Verify Deployment
  slug: raygun-create-and-verify-deployment-workflow
- description: List the monitored pages for an application and read one in detail.
  name: Raygun Inspect Application Page
  slug: raygun-inspect-application-page-workflow
- description: Read the latest deployment and drill into an error group it introduced.
  name: Raygun Inspect Latest Deployment Errors
  slug: raygun-inspect-latest-deployment-errors-workflow
- description: Resolve an application and look up a single affected customer by identifier.
  name: Raygun Look Up Affected Customer
  slug: raygun-lookup-customer-workflow
- description: Upload a source map for an application and confirm it is registered.
  name: Raygun Publish and Verify Source Map
  slug: raygun-publish-source-map-workflow
- description: Find an active error group in an application and mark it as resolved.
  name: Raygun Resolve Error Group
  slug: raygun-resolve-error-group-workflow
- description: Inspect an error group and its latest occurrence, then record a triage comment.
  name: Raygun Triage Error Group and Add Comment
  slug: raygun-triage-error-group-comment-workflow
artifact_total: 105
collections:
- collection_type: postman
  name: Raygun Applications API
  slug: postman-raygun-applications-api
- collection_type: postman
  name: Raygun Customers API
  slug: postman-raygun-customers-api
- collection_type: postman
  name: Raygun Deployments API
  slug: postman-raygun-deployments-api
- collection_type: postman
  name: Raygun Errors API
  slug: postman-raygun-errors-api
- collection_type: postman
  name: Raygun Flutter Symbols API
  slug: postman-raygun-flutter-symbols-api
- collection_type: postman
  name: Raygun Invitations API
  slug: postman-raygun-invitations-api
- collection_type: postman
  name: Raygun Metrics API
  slug: postman-raygun-metrics-api
- collection_type: postman
  name: Raygun Pages API
  slug: postman-raygun-pages-api
- collection_type: postman
  name: Raygun Plans API
  slug: postman-raygun-plans-api
- collection_type: postman
  name: Raygun Sessions API
  slug: postman-raygun-sessions-api
- collection_type: postman
  name: Raygun Source Maps API
  slug: postman-raygun-source-maps-api
- collection_type: postman
  name: Raygun Teams API
  slug: postman-raygun-teams-api
- collection_type: open
  name: Raygun applications API
  slug: open-raygun-applications-api
- collection_type: open
  name: Raygun applications customers API
  slug: open-raygun-customers-api
- collection_type: open
  name: Raygun applications deployments API
  slug: open-raygun-deployments-api
- collection_type: open
  name: Raygun applications errors API
  slug: open-raygun-errors-api
- collection_type: open
  name: Raygun applications flutter-symbols API
  slug: open-raygun-flutter-symbols-api
- collection_type: open
  name: Raygun applications invitations API
  slug: open-raygun-invitations-api
- collection_type: open
  name: Raygun applications metrics API
  slug: open-raygun-metrics-api
- collection_type: open
  name: Raygun applications pages API
  slug: open-raygun-pages-api
- collection_type: open
  name: Raygun applications plans API
  slug: open-raygun-plans-api
- collection_type: open
  name: Raygun API
  slug: open-raygun-public-api
- collection_type: open
  name: Raygun applications sessions API
  slug: open-raygun-sessions-api
- collection_type: open
  name: Raygun applications source-maps API
  slug: open-raygun-source-maps-api
- collection_type: open
  name: Raygun applications teams API
  slug: open-raygun-teams-api
- collection_type: open
  name: Raygun Outbound Webhooks
  slug: open-raygun-webhooks-asyncapi
common:
- group: other
  href: https://artifacts.apis.io/raygun/capabilities/raygun-capability-edges.yml
  title: Raygun Business Capability Map
  type: CapabilityMap
  url: capabilities/raygun-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.raygun.com/
- group: agent
  href: https://artifacts.apis.io/raygun/agentic-access/raygun-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/raygun-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/raygun/security/raygun-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/raygun-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/raygun/security/raygun-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/raygun-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/raygun/authentication/raygun-authentication.yml
  title: ''
  type: Authentication
  url: authentication/raygun-authentication.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/raygun/overview
- group: design
  href: https://artifacts.apis.io/raygun/arazzo/raygun-create-and-verify-deployment-workflow.yml
  title: Raygun Create and Verify Deployment
  type: Arazzo
  url: arazzo/raygun-create-and-verify-deployment-workflow.yml
- group: design
  href: https://artifacts.apis.io/raygun/arazzo/raygun-inspect-application-page-workflow.yml
  title: Raygun Inspect Application Page
  type: Arazzo
  url: arazzo/raygun-inspect-application-page-workflow.yml
- group: design
  href: https://artifacts.apis.io/raygun/arazzo/raygun-inspect-latest-deployment-errors-workflow.yml
  title: Raygun Inspect Latest Deployment Errors
  type: Arazzo
  url: arazzo/raygun-inspect-latest-deployment-errors-workflow.yml
- group: design
  href: https://artifacts.apis.io/raygun/arazzo/raygun-lookup-customer-workflow.yml
  title: Raygun Look Up Affected Customer
  type: Arazzo
  url: arazzo/raygun-lookup-customer-workflow.yml
- group: design
  href: https://artifacts.apis.io/raygun/arazzo/raygun-publish-source-map-workflow.yml
  title: Raygun Publish and Verify Source Map
  type: Arazzo
  url: arazzo/raygun-publish-source-map-workflow.yml
- group: design
  href: https://artifacts.apis.io/raygun/arazzo/raygun-resolve-error-group-workflow.yml
  title: Raygun Resolve Error Group
  type: Arazzo
  url: arazzo/raygun-resolve-error-group-workflow.yml
- group: design
  href: https://artifacts.apis.io/raygun/arazzo/raygun-triage-error-group-comment-workflow.yml
  title: Raygun Triage Error Group and Add Comment
  type: Arazzo
  url: arazzo/raygun-triage-error-group-comment-workflow.yml
- group: start
  title: ''
  type: Portal
  url: https://raygun.com
- group: docs
  title: ''
  type: Documentation
  url: https://raygun.com/documentation/
- group: docs
  title: Public API Guide
  type: Documentation
  url: https://raygun.com/documentation/product-guides/public-api/
- group: docs
  title: API Specifications (Swagger)
  type: Documentation
  url: https://api.raygun.io/v3/swagger/index.html
- group: docs
  title: Raygun OpenAPI 3.0 Spec
  type: OpenAPI
  url: https://api.raygun.io/v3/raygun-openapi-spec.json
- group: docs
  title: Crash Reporting Ingestion API
  type: Documentation
  url: https://raygun.com/documentation/product-guides/crash-reporting/api/
- group: docs
  title: RUM Pulse API
  type: Documentation
  url: https://raygun.com/documentation/product-guides/real-user-monitoring/api/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.raygun.com
- group: operate
  title: ''
  type: ChangeLog
  url: https://raygun.com/changelog
- group: company
  title: ''
  type: Blog
  url: https://raygun.com/blog/
- group: start
  title: ''
  type: GettingStarted
  url: https://raygun.com/documentation/
- group: commercial
  title: ''
  type: Pricing
  url: https://raygun.com/pricing
- group: start
  title: ''
  type: Signup
  url: https://app.raygun.com/signup
- group: operate
  title: ''
  type: Support
  url: https://raygun.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://raygun.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://raygun.com/privacy
- group: auth
  title: ''
  type: Security
  url: https://raygun.com/platform/security-and-compliance
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/MindscapeHQ
- group: build
  title: raygun4js (JavaScript)
  type: SDKs
  url: https://github.com/MindscapeHQ/raygun4js
- group: build
  title: raygun4net (.NET)
  type: SDKs
  url: https://github.com/MindscapeHQ/raygun4net
- group: build
  title: raygun4node (Node.js / TypeScript)
  type: SDKs
  url: https://github.com/MindscapeHQ/raygun4node
- group: build
  title: raygun4python
  type: SDKs
  url: https://github.com/MindscapeHQ/raygun4python
- group: build
  title: raygun4ruby
  type: SDKs
  url: https://github.com/MindscapeHQ/raygun4ruby
- group: build
  title: raygun4php
  type: SDKs
  url: https://github.com/MindscapeHQ/raygun4php
- group: build
  title: raygun4android (Kotlin)
  type: SDKs
  url: https://github.com/MindscapeHQ/raygun4android
- group: build
  title: raygun4flutter (Dart)
  type: SDKs
  url: https://github.com/MindscapeHQ/raygun4flutter
- group: build
  title: raygun4reactnative
  type: SDKs
  url: https://github.com/MindscapeHQ/raygun4reactnative
- group: build
  title: raygun4maui
  type: SDKs
  url: https://github.com/MindscapeHQ/raygun4maui
- group: build
  title: raygun4blazor
  type: SDKs
  url: https://github.com/MindscapeHQ/raygun4blazor
- group: build
  title: Raygun CLI
  type: Tools
  url: https://github.com/MindscapeHQ/raygun-cli
- group: build
  title: raygun4node AWS Lambda
  type: Tools
  url: https://github.com/MindscapeHQ/raygun4node-aws-lambda
- group: build
  title: ember-cli-raygun
  type: Plugin
  url: https://github.com/MindscapeHQ/ember-cli-raygun
- group: commercial
  href: https://artifacts.apis.io/raygun/plans/raygun-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/raygun-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/raygun/rate-limits/raygun-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/raygun-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/raygun/finops/raygun-finops.yml
  title: ''
  type: FinOps
  url: finops/raygun-finops.yml
- group: design
  href: https://artifacts.apis.io/raygun/vocabulary/raygun-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/raygun-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/raygun/rules/raygun-rules.yml
  title: ''
  type: SpectralRules
  url: rules/raygun-rules.yml
- group: commercial
  href: https://artifacts.apis.io/raygun/terms/raygun-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/raygun-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/raygun/privacy/raygun-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/raygun-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/raygun/compliance/raygun-compliance.yml
  title: ''
  type: Attestations
  url: compliance/raygun-compliance.yml
- group: other
  href: https://artifacts.apis.io/raygun/eligibility/raygun-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/raygun-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/raygun/ai-preferences/raygun-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/raygun-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/raygun/data-license/raygun-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/raygun-data-license.yml
created: '2026-05-25T00:00:00.000Z'
description: Raygun is an application monitoring platform that combines Crash Reporting, Real User Monitoring (RUM), and Application Performance Monitoring (APM) into a single observability product for web, mobile, and server applications. The Raygun Public API (v3) is a documented OpenAPI 3.0 surface at api.raygun.com/v3 covering applications, error groups, error instances, deployments, source maps, sessions, pages, customers, metrics, Flutter symbols, teams, invitations, and plans — authenticated with a Personal Access Token. A separate ingestion endpoint at api.raygun.com/entries accepts crash payloads from a broad fleet of native SDKs (JavaScript, .NET, Node, Python, Ruby, PHP, Android, Flutter, React Native, MAUI, Blazor) plus the Raygun CLI. Pricing is tiered (Basic, Team, Business, Enterprise) per product with on-demand per-event overages, 14-day free trial, and 180-day error retention.
examples:
- key_count: 2
  name: Raygun Crash Report Example
  slug: raygun-crash-report-example
- key_count: 8
  name: Raygun Create Deployment Example
  slug: raygun-create-deployment-example
- key_count: 10
  name: Raygun Error Group Example
  slug: raygun-error-group-example
features:
- Crash Reporting — error detection, deduplication into error groups, full stack-trace and breadcrumb context
- Real User Monitoring (RUM) — Core Web Vitals, sessions, pages, custom timings, customer drill-down
- Application Performance Monitoring (APM) — Apdex, sampling, flamechart diagnostics, trace search
- AI Error Resolution — LLM-powered analysis of stack traces with suggested fixes
- Deployment Tracking — release markers correlated with new/regressed error groups
- Source Maps and Flutter Symbols — symbolication of minified JS and Flutter mobile stack traces
- Spike Protection — runaway-event guardrail to prevent surprise overages
- Inbound Filters — drop unwanted events before they count toward quota (Team plan and above)
- Custom Dashboards and Custom Reports across all three products
- SAML SSO, role-based permissions, and team-scoped application access (Business plan and above)
- On-demand overage pricing — $0.001/error, $0.002/session, $0.002/trace
- 180-day error retention, 60-day session retention (custom for Enterprise)
- Native SDKs for JavaScript, .NET, Node.js, Python, Ruby, PHP, Android, iOS, Flutter, React Native, MAUI, Blazor
- Raygun CLI for deploys and source-map uploads from CI
- Integrations with Slack, GitHub, Bitbucket, GitLab, Azure DevOps, and Jira
- HIPAA, GDPR, CCPA, and PCI compliant
- Public OpenAPI 3.0 specification covering 53 operations across 12 resource tags
- Personal Access Token bearer auth for the v3 API; X-ApiKey for ingestion
finops:
- has_sources: true
  method: derived
  name: Raygun Finops
  primary_unit: 100,000 errors/mo
  service_category: ''
  slug: raygun-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/raygun.png
integrations:
- Slack
- GitHub
- GitHub Enterprise
- Bitbucket
- Bitbucket Server
- GitLab
- Azure DevOps
- Jira
json_schemas:
- name: application
  property_count: 8
  slug: raygun-application
- name: comment
  property_count: 4
  slug: raygun-comment
- name: customer
  property_count: 9
  slug: raygun-customer
- name: Raygun Deployment
  property_count: 10
  slug: raygun-deployment
- name: Raygun Error Group
  property_count: 0
  slug: raygun-error-group
- name: error-instance
  property_count: 15
  slug: raygun-error-instance
- name: error-instance-summary
  property_count: 2
  slug: raygun-error-instance-summary
- name: flutter-symbol
  property_count: 6
  slug: raygun-flutter-symbol
- name: invitation
  property_count: 7
  slug: raygun-invitation
- name: mobile-page
  property_count: 5
  slug: raygun-mobile-page
- name: plan
  property_count: 1
  slug: raygun-plan
- name: session-error
  property_count: 3
  slug: raygun-session-error
- name: page-view
  property_count: 3
  slug: raygun-session-page-view
- name: session
  property_count: 18
  slug: raygun-session
- name: source-map
  property_count: 9
  slug: raygun-source-map
- name: team
  property_count: 4
  slug: raygun-team
- name: web-page
  property_count: 5
  slug: raygun-web-page
jsonld:
- class_count: 0
  name: Raygun Context
  property_count: 12
  slug: raygun-context
layout: provider
modified: '2026-05-30'
name: Raygun
nav: Providers
network: true
overview: 'Raygun publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 15 APIs, including Applications API, Errors API, Deployments API, and 12 more. Tagged areas include Observability, Crash Reporting, Real User Monitoring, Application Performance Monitoring, and Error Tracking.


  The Raygun catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Raygun''s developer surface includes authentication, developer portal, documentation, changelog, engineering blog, getting-started guide, pricing, and 50 more developer resources.'
plans:
- name: Raygun Plans Pricing
  plan_count: 15
  slug: raygun-plans-pricing
- name: Raygun Price Estimates
  plan_count: 0
  slug: raygun-price-estimates
random_paper: 22
rate_limits:
- limit_count: 0
  name: Raygun Rate Limits
  slug: raygun-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Raygun — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: raygun-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 52
  extends:
  - spectral:oas
  name: Raygun API Rules
  rule_count: 11
  severity_counts:
    error: 1
    hint: 0
    info: 2
    warn: 8
  slug: raygun-rules
score:
  band: strong
  composite: 64.0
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
    base: 62.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.98
  coverage:
    artifact_dirs: 34
    catalog_earned: 73.0
    catalog_earned_first_party: 12.0
    catalog_gap: 42.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 93.6
    contract_governance: 27.3
    contract_quality: 72.4
    developer_ergonomics: 61.6
    discoverability: 57.1
    operational_transparency: 33.3
  previous_composite: 64.0
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 92.3
      total: 13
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
screenshot: https://apis.io/screenshots/raygun/raygun-2026-06-20T192616.png
security:
- kind: authentication
  name: Raygun Authentication
  slug: raygun-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Raygun Domain Security
  slug: raygun-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Raygun Trust Center
  slug: raygun-trust-center
  summary_line: HIPAA, GDPR
slug: raygun
tags:
- Observability
- Crash Reporting
- Real User Monitoring
- Application Performance Monitoring
- Error Tracking
- Errors
- Monitoring
- DevOps
- Source Maps
- Deployment
website: https://www.raygun.com/
---
