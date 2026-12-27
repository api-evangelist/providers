---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: false
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 55
  human_in_the_loop: 2
  name: monit-rs Agentic Access
  operation_count: 131
  slug: monit-rs-agentic-access
  summary_line: 131 operations · 55 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://monit.rs
  baseurl_source: declared
  description: The ai-analyses API from monit-rs — 3 operation(s) for ai-analyses.
  name: monit-rs AI Analyses API
  phrasing_intents:
  - id: getApiV1AiAnalyses
    intent: List AI regression analyses
    question: Which AI analyses exist for a given endpoint?
  - id: getApiV1AiAnalysesByAnalysisId
    intent: Get one AI analysis
    question: What does a single AI analysis contain?
  - id: postApiV1AiAnalysesRegressionsByRegressionIdRegenerate
    intent: Regenerate an AI analysis for a regression
    question: How do I get a fresh AI analysis for a regression?
  phrasing_ops: 3
  slug: monit-rs-ai-analyses-api
- baseURL: https://monit.rs
  baseurl_source: declared
  description: Manage alert channels.
  name: monit-rs Alerts API
  phrasing_intents:
  - id: getApiV1AlertsChannels
    intent: List alert channels
    question: Which alert channels are configured for my account?
  - id: postApiV1AlertsChannels
    intent: Create an alert channel
    question: How do I get alerts sent to Slack or email?
  - id: deleteApiV1AlertsChannelsByChannelId
    intent: Delete an alert channel
    question: How do I stop a channel from receiving alerts?
  - id: patchApiV1AlertsChannelsByChannelId
    intent: Update an alert channel
    question: Can I change the severity threshold of an existing alert channel?
  - id: getApiV1EscalationPolicies
    intent: List escalation policies
    question: What escalation policies are set up for my account?
  - id: postApiV1EscalationPolicies
    intent: Create an escalation policy
    question: How do I set up a new escalation policy?
  - id: deleteApiV1EscalationPoliciesByPolicyId
    intent: Delete an escalation policy
    question: How do I remove an escalation policy?
  - id: getApiV1EscalationStatus
    intent: Check escalation status
    question: Is my escalation policy currently escalating?
  phrasing_ops: 15
  slug: monit-rs-alerts-api
- baseURL: https://monit.rs
  baseurl_source: declared
  description: Manage your API keys for authenticated access.
  name: monit-rs API Keys API
  phrasing_intents:
  - id: postApiV1ApiKeys
    intent: Create an API key
    question: How do I generate a new API key with specific scopes?
  - id: getApiV1ApiKeys
    intent: List my API keys
    question: Which API keys have I created?
  - id: deleteApiV1ApiKeysByKeyId
    intent: Revoke an API key
    question: How do I revoke an API key I no longer need?
  phrasing_ops: 3
  slug: monit-rs-api-keys-api
- baseURL: https://monit.rs
  baseurl_source: declared
  description: Shields.io-compatible SVG badges for embedding in READMEs.
  name: monit-rs Badges API
  phrasing_intents:
  - id: getStabilityBadge
    intent: Get a stability badge for a tracked API
    question: How do I show how many breaking changes a tracked API had in the last 90 days?
  - id: getBadge{slug}Svg
    intent: Get a status page badge
    question: Can I get a short status badge for a published status page?
  phrasing_ops: 2
  slug: monit-rs-badges-api
- baseURL: https://monit.rs
  baseurl_source: declared
  conformant_ops: 0
  description: Read tracked-API drift data (per-vendor entries, stability metrics, recent changes).
  name: monit-rs Changelog API
  phrasing_intents:
  - id: getChangesForSlug
    intent: Get recent changes for a tracked API
    question: What breaking changes were made to Stripe's API in the last few days?
  - id: getApiV1ChangelogApis
    intent: List tracked public APIs with stability scores
    question: Which public APIs does Monit track, and what are their stability scores?
  - id: getApiV1ChangelogApisBySlug
    intent: Get a tracked API and its recent changes
    question: What changes were detected for one tracked API in its latest changelog entries?
  - id: getApiV1ChangelogApisBySlugEntriesByEntryId
    intent: Get one changelog entry with its changes
    question: What exactly changed in a single changelog entry for an API?
  phrasing_ops: 4
  slug: monit-rs-changelog-api
- baseURL: https://monit.rs
  baseurl_source: declared
  description: The dashboard API from monit-rs — 4 operation(s) for dashboard.
  name: monit-rs Dashboard API
  phrasing_intents:
  - id: getApiV1Dashboard
    intent: Get the account dashboard summary
    question: How many endpoints and open incidents does my account have?
  - id: getApiV1DashboardHeatmaps
    intent: Get uptime heatmaps per endpoint
    question: How has uptime varied per endpoint over the last few days?
  - id: getApiV1DashboardResponseTimes
    intent: Get response-time history
    question: What has my account's response time looked like over the last few hours?
  - id: getApiV1DashboardUptimeHistory
    intent: Get uptime history across the account
    question: What is the overall uptime history for my account?
  phrasing_ops: 4
  slug: monit-rs-dashboard-api
- baseURL: https://monit.rs
  baseurl_source: declared
  description: The dependencies API from monit-rs — 1 operation(s) for dependencies.
  name: monit-rs Dependencies API
  phrasing_intents:
  - id: getApiV1DashboardDependencyGraph
    intent: See which endpoints fail together
    question: Which of my endpoints fail at the same time?
  phrasing_ops: 1
  slug: monit-rs-dependencies-api
- baseURL: https://monit.rs
  baseurl_source: declared
  description: Manage and query endpoint monitors.
  name: monit-rs Endpoints API
  phrasing_intents:
  - id: postApiV1Endpoints
    intent: Create an endpoint monitor
    question: How do I start monitoring a new URL?
  - id: getApiV1Endpoints
    intent: List the endpoints I monitor
    question: Which endpoints am I monitoring?
  - id: patchApiV1EndpointsByEndpointId
    intent: Update an endpoint
    question: Can I edit the details of an existing endpoint?
  - id: deleteApiV1EndpointsByEndpointId
    intent: Delete an endpoint monitor
    question: How do I stop monitoring a URL and delete its monitor?
  - id: getApiV1EndpointsByEndpointId
    intent: Get one endpoint monitor
    question: What URL and interval does a specific endpoint monitor use?
  - id: getApiV1EndpointsByEndpointIdSecurityFindings
    intent: List security findings for an endpoint
    question: What security findings were found against a monitored endpoint?
  - id: patchApiV1EndpointsByEndpointIdOpenapiSpec
    intent: Set an endpoint's OpenAPI spec URL
    question: How do I point an endpoint monitor at an OpenAPI spec for contract testing?
  - id: postApiV1EndpointsImportOpenapi
    intent: Create endpoint monitors from an OpenAPI spec
    question: Can I bulk-create endpoint monitors from an OpenAPI spec?
  phrasing_ops: 25
  slug: monit-rs-endpoints-api
- baseURL: https://monit.rs
  baseurl_source: declared
  description: Atom/RSS feeds for machine consumption.
  name: monit-rs Feeds API
  phrasing_intents:
  - id: getVendorFeed
    intent: Get a vendor's changelog feed
    question: How do I get the changelog entries for one tracked vendor?
  - id: getGlobalFeed
    intent: Get the latest changes across all vendors
    question: What's the newest changelog entry across every tracked vendor?
  - id: getBlogFeed
    intent: Get the monit.rs blog feed
    question: Where are the data-driven analysis posts about API stability?
  - id: getSitemap
    intent: Get the public sitemap
    question: Which pages are on the monit.rs site?
  - id: getChangelogRss
    intent: Get the breaking changes feed
    question: How do I see every breaking change across all vendors?
  phrasing_ops: 5
  slug: monit-rs-feeds-api
- baseURL: https://monit.rs
  baseurl_source: declared
  description: Create and retrieve incidents.
  name: monit-rs Incidents API
  phrasing_intents:
  - id: getApiV1Incidents
    intent: List incidents
    question: What incidents are open in Monit?
  - id: getApiV1IncidentsByIncidentId
    intent: Get an incident
    question: What is the status of a specific incident?
  - id: postApiV1IncidentsByIncidentIdAck
    intent: Acknowledge an incident
    question: How do I acknowledge an incident I've seen?
  - id: postApiV1IncidentsByIncidentIdAssign
    intent: Assign an incident to a user
    question: How do I hand an incident over to a teammate?
  - id: postApiV1IncidentsByIncidentIdResolve
    intent: Resolve an incident
    question: How do I close an incident as resolved?
  phrasing_ops: 5
  slug: monit-rs-incidents-api
- baseURL: https://monit.rs
  baseurl_source: declared
  description: Push probe results and retrieve probe details.
  name: monit-rs Ingestion API
  phrasing_intents:
  - id: postApiV1Probes
    intent: Report a probe result
    question: How do I report that a probe check passed or failed?
  - id: getApiV1ProbesByProbeId
    intent: Get a probe result
    question: What was the result of a probe I already pushed?
  - id: postApiV1HeartbeatsByToken
    intent: Ping a heartbeat monitor
    question: How do I send a cron-liveness ping to keep a monitor alive?
  - id: getApiV1HeartbeatsByToken
    intent: Ping a heartbeat monitor (GET)
    question: How do I send a heartbeat ping to a monitor using GET?
  - id: headApiV1HeartbeatsByToken
    intent: Ping a heartbeat monitor (HEAD)
    question: How do I send a heartbeat ping to a monitor using HEAD?
  - id: postApiV1HeartbeatsByTokenFail
    intent: Report a failed heartbeat run (POST)
    question: How do I report a failed run for a heartbeat monitor using POST?
  - id: getApiV1HeartbeatsByTokenFail
    intent: Report a monitor as failed
    question: How do I mark a monitor's run as failed without sending a ping?
  - id: postApiV1Incidents
    intent: Push a custom incident
    question: How do I open or acknowledge an incident from my own agent?
  phrasing_ops: 10
  slug: monit-rs-ingestion-api
- baseURL: https://monit.rs
  baseurl_source: declared
  conformant_ops: 0
  description: Authenticated API endpoints.
  name: monit-rs Public API
  phrasing_intents:
  - id: getApiV1Me
    intent: See who I am
    question: Which email, tier and rate limits apply to my current API key?
  - id: getApiV1PublicChangelogSubscribeUnsubscribe
    intent: Unsubscribe from changelog emails
    question: How do I stop receiving changelog notifications by email?
  - id: getApiV1PublicDigestConfirm
    intent: Confirm a digest subscription
    question: How do I confirm my digest subscription after clicking the link?
  - id: getApiV1PublicDigestUnsubscribe
    intent: Unsubscribe from digest emails
    question: How do I stop receiving the digest by email?
  - id: postApiV1PublicDigestUnsubscribe
    intent: Unsubscribe from the digest
    question: Can I unsubscribe from the digest by posting a token?
  - id: getApiV1PublicGeo
    intent: Find the probe region for my IP
    question: Which probe region is best for my IP address?
  - id: getApiV1PublicHeroFeed
    intent: See recent breaking changes
    question: What breaking changes are on the marketing homepage right now?
  - id: getApiV1PublicMarketplaceActionUsage
    intent: Get GitHub Action usage counters
    question: How many times has the GitHub Action been used?
  phrasing_ops: 13
  slug: monit-rs-public-api-api
- baseURL: https://monit.rs
  baseurl_source: declared
  description: Query API regressions and schema diffs.
  name: monit-rs Regressions API
  phrasing_intents:
  - id: getApiV1Regressions
    intent: List regression detections
    question: Which API endpoint regressions has Monit detected?
  - id: getApiV1RegressionsByRegressionId
    intent: Get a regression detection
    question: What exactly did Monit find in a particular regression?
  - id: postApiV1RegressionsByRegressionIdAcknowledge
    intent: Acknowledge a regression
    question: How do I mark a regression as acknowledged?
  - id: getApiV1RegressionsByRegressionIdAnalyses
    intent: Read AI analyses for a regression
    question: What does the AI analysis say about a regression?
  - id: deleteApiV1RegressionsByRegressionIdArchive
    intent: Remove a regression's archive page
    question: Can I take down a regression's public archive page?
  - id: postApiV1RegressionsByRegressionIdArchive
    intent: Archive a regression to a public URL
    question: How do I publish a regression to a permanent public URL?
  - id: getApiV1RegressionsByRegressionIdDiffContext
    intent: Compare baseline and current responses for a regression
    question: How do I see the baseline and current response side by side for a regression?
  - id: getApiV1RegressionsByRegressionIdMarkdown
    intent: Render a regression as Markdown for an issue
    question: Can I paste a regression into a GitHub issue as Markdown?
  phrasing_ops: 13
  slug: monit-rs-regressions-api
- baseURL: https://monit.rs
  baseurl_source: declared
  description: The security-findings API from monit-rs — 3 operation(s) for security-findings.
  name: monit-rs Security Findings API
  phrasing_intents:
  - id: getApiV1SecurityFindings
    intent: List security findings for my account
    question: Which security findings does Monit have for my account?
  - id: getApiV1SecurityFindingsByFindingId
    intent: Get one security finding
    question: What does a single security finding contain?
  - id: getApiV1EndpointsByEndpointIdSecurityFindings
    intent: List security findings for a monitored endpoint
    question: Which security vulnerabilities has Monit found on a specific endpoint?
  phrasing_ops: 3
  slug: monit-rs-security-findings-api
- baseURL: https://monit.rs
  baseurl_source: declared
  conformant_ops: 0
  description: Aggregated cross-vendor statistics.
  name: monit-rs Stats API
  phrasing_intents:
  - id: getPublicStats
    intent: Get global Monit stats
    question: How many APIs does Monit track globally?
  phrasing_ops: 1
  slug: monit-rs-stats-api
- baseURL: https://monit.rs
  baseurl_source: declared
  description: Manage public status pages.
  name: monit-rs Status Pages API
  phrasing_intents:
  - id: getApiV1StatusPages
    intent: List status pages
    question: Which status pages do I have?
  - id: postApiV1StatusPages
    intent: Create a status page
    question: How do I create a status page for my service?
  - id: getApiV1StatusPagesByPageId
    intent: Get a status page by id
    question: What are the details of a status page?
  - id: patchApiV1StatusPagesByPageId
    intent: Update a status page
    question: Can I rename or re-order a status page?
  - id: deleteApiV1StatusPagesByPageId
    intent: Delete a status page
    question: How do I delete a status page?
  - id: postApiV1StatusPagesByPageIdEndpoints
    intent: Add an endpoint to a status page
    question: How do I add an endpoint to a status page?
  - id: deleteApiV1StatusPagesByPageIdEndpointsBySpeId
    intent: Remove an endpoint from a status page
    question: How do I detach an endpoint from a status page?
  phrasing_ops: 7
  slug: monit-rs-status-pages-api
- baseURL: https://monit.rs
  baseurl_source: declared
  description: Opt-in email digest + Slack/Discord webhook subscriptions. Every subscription requires double-opt-in confirmation.
  name: monit-rs Subscriptions API
  phrasing_intents:
  - id: subscribeToDigest
    intent: Subscribe an email to the changelog digest
    question: How do I sign up for the weekly changelog email?
  - id: subscribeChangelogWebhook
    intent: Subscribe a webhook to changelog notifications
    question: How do I get notified in Slack or Discord when a changelog entry is published?
  phrasing_ops: 2
  slug: monit-rs-subscriptions-api
- baseURL: https://monit.rs
  baseurl_source: declared
  description: The tools API from monit-rs — 3 operation(s) for tools.
  name: monit-rs Tools API
  phrasing_intents:
  - id: postApiV1ToolsOpenapiDiff
    intent: Diff two OpenAPI specs and classify changes
    question: How do I compare two OpenAPI specs and see what changed?
  - id: postApiV1ToolsOpenapiDiffShare
    intent: Publish an OpenAPI diff result to a shareable link
    question: How do I share an OpenAPI diff result so others can view it?
  - id: getApiV1ToolsOpenapiDiffShareBySlug
    intent: Retrieve a shared OpenAPI diff
    question: How do I view an OpenAPI diff I was given a share link for?
  phrasing_ops: 3
  slug: monit-rs-tools-api
- baseURL: https://monit.rs
  baseurl_source: declared
  description: The users API from monit-rs — 2 operation(s) for users.
  name: monit-rs Users API
  phrasing_intents:
  - id: getApiV1UsersMe
    intent: Get the current user
    question: How do I see the user record for the account I'm signed in as?
  - id: patchApiV1UsersMe
    intent: Update my own user settings
    question: How do I turn off email alerts for my own account?
  - id: deleteApiV1UsersMe
    intent: Soft-delete the current user
    question: Can I delete my own account and get it back within 30 days?
  - id: getApiV1UsersMeExport
    intent: Export all data for the current user
    question: Can I download everything stored about my own account for GDPR portability?
  phrasing_ops: 4
  slug: monit-rs-users-api
- baseURL: https://monit.rs
  baseurl_source: declared
  description: Manage webhook subscriptions and delivery attempts.
  name: monit-rs Webhooks API
  phrasing_intents:
  - id: getApiV1Webhooks
    intent: List webhook subscriptions
    question: Which webhooks are subscribed to my account?
  - id: postApiV1Webhooks
    intent: Subscribe a URL to events
    question: How do I get Monit to send events to my own endpoint?
  - id: patchApiV1WebhooksBySubId
    intent: Update a webhook subscription
    question: Can I change the URL or events a webhook sends to?
  - id: deleteApiV1WebhooksBySubId
    intent: Delete a webhook subscription
    question: Can I remove a webhook subscription I no longer need?
  - id: getApiV1WebhooksBySubIdDeliveries
    intent: List a webhook's delivery attempts
    question: Why did a webhook fail to reach my endpoint?
  - id: postApiV1WebhooksBySubIdDeliveriesByDeliveryIdRetry
    intent: Retry a failed webhook delivery
    question: Can I resend a webhook delivery that failed?
  - id: postApiV1WebhooksBySubIdTest
    intent: Send a test event to a webhook
    question: How do I check that a new webhook endpoint accepts events?
  - id: postApiV1WebhooksResend
    intent: Resend a failed webhook delivery
    question: How do I retry a webhook delivery that failed?
  phrasing_ops: 8
  slug: monit-rs-webhooks-api
artifact_total: 49
common:
- group: other
  href: https://artifacts.apis.io/monit-rs/capabilities/monit-rs-capability-edges.yml
  title: monit-rs Business Capability Map
  type: CapabilityMap
  url: capabilities/monit-rs-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/monit-rs/agentic-access/monit-rs-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/monit-rs-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/monit-rs/rules/monit-rs-rules.yml
  title: ''
  type: Spectral
  url: rules/monit-rs-rules.yml
- group: design
  href: https://artifacts.apis.io/monit-rs/json-ld/monit-rs-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/monit-rs-context.jsonld
- group: design
  href: https://artifacts.apis.io/monit-rs/vocabulary/monit-rs-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/monit-rs-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/monit-rs/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/monit-rs/data-model/monit-rs-data-model.yml
  title: ''
  type: DataModel
  url: data-model/monit-rs-data-model.yml
- group: design
  href: https://artifacts.apis.io/monit-rs/errors/monit-rs-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/monit-rs-problem-types.yml
- group: design
  href: https://artifacts.apis.io/monit-rs/conformance/monit-rs-conformance.yml
  title: ''
  type: Conformance
  url: conformance/monit-rs-conformance.yml
- group: agent
  href: https://artifacts.apis.io/monit-rs/llms/monit-rs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/monit-rs-llms.txt
- group: auth
  href: https://artifacts.apis.io/monit-rs/well-known/monit-rs-status-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/monit-rs-status-security.txt
- group: auth
  href: https://artifacts.apis.io/monit-rs/well-known/monit-rs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/monit-rs-security.txt
- group: auth
  href: https://artifacts.apis.io/monit-rs/well-known/monit-rs-monit-rs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/monit-rs-monit-rs-security.txt
- group: auth
  href: https://artifacts.apis.io/monit-rs/well-known/monit-rs-dashboard-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/monit-rs-dashboard-security.txt
- group: auth
  href: https://artifacts.apis.io/monit-rs/well-known/monit-rs-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/monit-rs-app-security.txt
- group: auth
  href: https://artifacts.apis.io/monit-rs/well-known/monit-rs-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/monit-rs-api-security.txt
- group: agent
  href: https://artifacts.apis.io/monit-rs/well-known/monit-rs-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/monit-rs-well-known.yml
- group: other
  href: https://artifacts.apis.io/monit-rs/hosts/monit-rs-hosts.yml
  title: ''
  type: Hosts
  url: hosts/monit-rs-hosts.yml
- group: other
  href: https://artifacts.apis.io/monit-rs/vendors/monit-rs-vendors.yml
  title: ''
  type: Vendors
  url: vendors/monit-rs-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://monit.rs/security
- group: operate
  title: ''
  type: ChangeLog
  url: https://monit.rs/changelog
- group: auth
  href: https://artifacts.apis.io/monit-rs/security/monit-rs-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/monit-rs-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/monit-rs/security/monit-rs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/monit-rs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://monit.rs/
- group: docs
  title: ''
  type: Documentation
  url: https://monit.rs/docs/api
- group: docs
  title: ''
  type: APIReference
  url: https://monit.rs/api-docs
- group: start
  title: ''
  type: GettingStarted
  url: https://monit.rs/docs
- group: company
  title: ''
  type: Blog
  url: https://monit.rs/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://monit.rs/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://monit.rs/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://monit.rs/privacy
- group: operate
  title: ''
  type: Support
  url: https://monit.rs/contact
- group: other
  href: https://artifacts.apis.io/monit-rs/privacy/monit-rs-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/monit-rs-privacy-policy.yml
created: '2026-10-30'
description: Monit.rs provides a regression-aware API monitoring service that tracks API response changes, reviews field-level differences, and tests alerts. It offers OpenAPI contract checks, security fuzz testing, uptime monitoring, status pages, and AI-generated change explanations. Users can start with three free endpoints and access both anonymous changelog data and authenticated endpoints via API keys.
image: https://monit.rs/social-preview.png
json_schemas:
- name: AlertChannelTestResponse
  property_count: 2
  slug: monit-rs-alert-channel-test-response
- name: AlertDeliveryJobResponse
  property_count: 7
  slug: monit-rs-alert-delivery-job-response
- name: AlertHistoryResponse
  property_count: 9
  slug: monit-rs-alert-history-response
- name: AlertReadinessResponse
  property_count: 5
  slug: monit-rs-alert-readiness-response
- name: ChangelogEntry
  property_count: 7
  slug: monit-rs-changelog-entry
- name: ChangelogSubscribeRequest
  property_count: 3
  slug: monit-rs-changelog-subscribe-request
- name: DigestSubscribeRequest
  property_count: 2
  slug: monit-rs-digest-subscribe-request
- name: EndpointDetail
  property_count: 18
  slug: monit-rs-endpoint-detail
- name: EndpointResponse
  property_count: 14
  slug: monit-rs-endpoint-response
- name: IncidentDetailResponse
  property_count: 33
  slug: monit-rs-incident-detail-response
- name: IncidentIngestRequest
  property_count: 5
  slug: monit-rs-incident-ingest-request
- name: IncidentIngestResponse
  property_count: 3
  slug: monit-rs-incident-ingest-response
- name: NotificationDeliveryJobResponse
  property_count: 9
  slug: monit-rs-notification-delivery-job-response
- name: OpenAPIDiffRequest
  property_count: 4
  slug: monit-rs-open-apidiff-request
- name: OpenAPIImportPreviewResponse
  property_count: 9
  slug: monit-rs-open-apiimport-preview-response
- name: OpenAPIImportRequest
  property_count: 9
  slug: monit-rs-open-apiimport-request
- name: ProbeIngestRequest
  property_count: 8
  slug: monit-rs-probe-ingest-request
- name: PublicStats
  property_count: 4
  slug: monit-rs-public-stats
- name: RegressionResponse
  property_count: 13
  slug: monit-rs-regression-response
- name: _ShareDiffIn
  property_count: 1
  slug: monit-rs-share-diff-in
jsonld:
- class_count: 42
  name: Monit Rs Context
  property_count: 152
  slug: monit-rs-context
layout: provider
modified: '2026-10-30'
name: monit-rs
nav: Providers
network: true
overview: 'monit-rs publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 20 APIs, including AI Analyses API, Alerts API, API Keys API, and 17 more. Tagged areas include API Monitoring, API Regression Detection, Schema Monitoring, Endpoint Monitoring, and API Security Testing.


  The monit-rs catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  monit-rs'' developer surface includes changelog, documentation, API reference, getting-started guide, engineering blog, pricing, support, and 26 more developer resources.'
plans:
- name: monit-rs Plans Pricing
  plan_count: 0
  slug: monit-rs-plans-pricing
random_paper: 25
rules:
- authorship: generated
  effective_rule_count: 51
  extends:
  - spectral:oas
  name: monit-rs API Rules
  rule_count: 10
  severity_counts:
    error: 8
    hint: 0
    info: 1
    warn: 1
  slug: monit-rs-rules
score:
  band: developing
  composite: 44.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.71
      facet: regulatory
      mean: 15.1
      score: 26.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 43.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.6
  coverage:
    artifact_dirs: 34
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 22.0
    contract_quality: 72.2
    developer_ergonomics: 27.3
    discoverability: 83.9
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 44.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 20
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/monit-rs/monit-rs-2026-11-03T135832.png
security:
- kind: authentication
  name: monit-rs Authentication
  slug: monit-rs-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: monit-rs Domain Security
  slug: monit-rs-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: monit-rs Vulnerability Disclosure
  slug: monit-rs-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: get-changes-for-slug
  slug: monit-rs-get-changes-for-slug
  url: https://artifacts.apis.io/monit-rs/skills/monit-rs-get-changes-for-slug.md
- name: get-public-stats
  slug: monit-rs-get-public-stats
  url: https://artifacts.apis.io/monit-rs/skills/monit-rs-get-public-stats.md
slug: monit-rs
tags:
- API Monitoring
- API Regression Detection
- Schema Monitoring
- Endpoint Monitoring
- API Security Testing
- OpenAPI Contract Testing
- Uptime Monitoring
- Status Pages
- Slack Alerts
- PagerDuty Alerts
website: https://monit.rs/
---
