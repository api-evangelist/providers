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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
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
    openapi_examples: partial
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
  score: 23.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 60
  human_in_the_loop: 10
  name: Sematext Agentic Access
  operation_count: 94
  slug: sematext-agentic-access
  summary_line: 94 operations · 60 acting · 10 human-in-the-loop
api_count: 1
apis:
- description: Elasticsearch-API-compatible endpoint for indexing log events (including _bulk) and searching them, addressed by Logs App token. No standalone contract is published; it follows the Elasticsearch API.
  name: Sematext Logs API (Elasticsearch-compatible)
  slug: sematext-logs-api
- description: HTTP API for posting and searching events (deployments, alerts, other annotations) against an App token, correlated with metrics and logs in Sematext Cloud.
  name: Sematext Events API
  slug: sematext-events-api
- baseURL: https://apps.sematext.com
  baseurl_source: declared
  description: The Alert Notifications API from Sematext — 2 operation(s) for alert notifications.
  name: Sematext Alert Notifications API
  phrasing_intents:
  - id: getAlertNotificationsForUserUsingPOST
    intent: List a user's alert notifications
    question: What alert notifications has a user received?
  - id: getAlertNotificationsForAppUsingPOST
    intent: List an app's alert notifications
    question: What alert notifications has an app received?
  phrasing_ops: 2
  slug: sematext-alert-notifications-api
- baseURL: https://apps.sematext.com
  baseurl_source: declared
  description: The Alerts API from Sematext — 5 operation(s) for alerts.
  name: Sematext Alerts API
  phrasing_intents:
  - id: deleteAlertRuleUsingDELETE_1
    intent: Delete an alert rule
    question: How do I delete an alert rule I no longer need?
  - id: createAlertUsingPOST_1
    intent: Create an alert rule
    question: How do I create a new alert rule for my app?
  - id: enableAlertRuleUsingPUT
    intent: Enable an alert rule
    question: How do I turn an alert rule back on after disabling it?
  - id: getAlertRulesForAppUsingGET_1
    intent: List alert rules for an app
    question: Which alert rules are configured for a particular app?
  - id: disableAlertRuleUsingPUT_1
    intent: Disable an alert rule
    question: How do I temporarily stop an alert rule without deleting it?
  phrasing_ops: 5
  slug: sematext-alerts-api
- baseURL: https://apps.sematext.com
  baseurl_source: declared
  description: The App guests API from Sematext — 1 operation(s) for app guests.
  name: Sematext App guests API
  phrasing_intents:
  - id: inviteAppGuestsUsingPOST_1
    intent: Invite a guest to an app
    question: How do I invite a colleague to an app?
  phrasing_ops: 1
  slug: sematext-app-guests-api
- baseURL: https://apps.sematext.com
  baseurl_source: declared
  description: The App IPs API from Sematext — 2 operation(s) for app ips.
  name: Sematext App IPs API
  phrasing_intents:
  - id: updateAppIp
    intent: Replace an authorized IP on a Logs App
    question: How do I swap out an old authorized IP for a new one on my Logs App?
  - id: deleteAppIp
    intent: Revoke an authorized IP from a Logs App
    question: How do I revoke an IP address from a Logs App?
  - id: getAppIps
    intent: List authorized IPs of a Logs App
    question: Which IP addresses are authorized on my Logs App?
  - id: createAppIp
    intent: Authorize an IP for a Logs App
    question: How do I allow a new IP address to send logs to my Logs App?
  phrasing_ops: 4
  slug: sematext-app-ips-api
- baseURL: https://apps.sematext.com
  baseurl_source: declared
  description: The App tokens API from Sematext — 3 operation(s) for app tokens.
  name: Sematext App tokens API
  phrasing_intents:
  - id: updateAppToken_1
    intent: Enable, disable or rename an app token
    question: How do I disable an app token without deleting it?
  - id: deleteAppToken
    intent: Delete an app token
    question: How do I revoke an app token?
  - id: getAppTokens_1
    intent: List an app's tokens
    question: Which tokens are currently attached to an app?
  - id: createAppToken
    intent: Create an app token
    question: How do I create a new token for an app?
  - id: regenerateAppToken
    intent: Regenerate an app token
    question: How do I rotate an app token by generating a new one?
  phrasing_ops: 5
  slug: sematext-app-tokens-api
- baseURL: https://apps.sematext.com
  baseurl_source: declared
  description: The Apps API from Sematext — 5 operation(s) for apps.
  name: Sematext Apps API
  phrasing_intents:
  - id: getAppTypesUsingGET
    intent: List app types available to my account
    question: Which app types can I create with my account?
  - id: getUsingGET
    intent: Get details of one app
    question: How do I see the details of a single app?
  - id: updateUsingPUT_1
    intent: Update an app's settings
    question: How do I change an app's sampling or max events?
  - id: deleteUsingDELETE_1
    intent: Delete an app
    question: How do I delete an app I no longer use?
  - id: listUsingGET
    intent: List all my apps
    question: Which apps does my account have?
  - id: createExperienceApp_1
    intent: Create an Experience app
    question: How do I create an Experience app?
  - id: listAppsUsersUsingGET_1
    intent: List users of my apps
    question: Who are the users of the apps my account can see?
  - id: updateDescriptionUsingPUT
    intent: Update an app's description
    question: How do I change the description of an app?
  phrasing_ops: 8
  slug: sematext-apps-api
- baseURL: https://apps.sematext.com
  baseurl_source: declared
  description: The Billing API from Sematext — 3 operation(s) for billing.
  name: Sematext Billing API
  phrasing_intents:
  - id: listAvailablePlansUsingGET_1
    intent: List billing plans available to an app
    question: Which billing plans can I choose for an app?
  - id: getDetailedInvoiceUsingGET
    intent: Get an invoice for a service
    question: How much did I pay for a service last month?
  - id: updatePlanUsingPUT_1
    intent: Change an app's billing plan
    question: How do I upgrade an app to a higher plan?
  phrasing_ops: 3
  slug: sematext-billing-api
- baseURL: https://apps.sematext.com
  baseurl_source: declared
  description: The Experience App API from Sematext — 1 operation(s) for experience app.
  name: Sematext Experience App API
  phrasing_intents:
  - id: createExperienceApp_1
    intent: Create an Experience App
    question: How do I create an Experience App for my users?
  phrasing_ops: 1
  slug: sematext-experience-app-api
- baseURL: https://apps.sematext.com
  baseurl_source: declared
  description: The Logs App API from Sematext — 1 operation(s) for logs app.
  name: Sematext Logs App API
  phrasing_intents:
  - id: createLogseneApplication
    intent: Create a Logsene app
    question: How do I create a Logsene app for my logs?
  phrasing_ops: 1
  slug: sematext-logs-app-api
- baseURL: https://apps.sematext.com
  baseurl_source: declared
  description: The Logs App usage API from Sematext — 1 operation(s) for logs app usage.
  name: Sematext Logs App usage API
  phrasing_intents:
  - id: getForRangeUsingGET
    intent: Get Logs App usage for a date range
    question: How many logs did my Logs App ingest between two dates?
  phrasing_ops: 1
  slug: sematext-logs-app-usage-api
- baseURL: https://apps.sematext.com
  baseurl_source: declared
  description: The Monitoring App API from Sematext — 1 operation(s) for monitoring app.
  name: Sematext Monitoring App API
  phrasing_intents:
  - id: createSpmApplication
    intent: Create a Monitoring App
    question: How do I create a new Monitoring App for my infrastructure?
  phrasing_ops: 1
  slug: sematext-monitoring-app-api
- baseURL: https://apps.sematext.com
  baseurl_source: declared
  description: The Notifications API from Sematext — 2 operation(s) for notifications.
  name: Sematext Notifications API
  phrasing_intents:
  - id: disableUsingPUT
    intent: Disable a notification hook
    question: How do I turn off a notification integration I no longer use?
  - id: enableUsingPUT_1
    intent: Enable a notification hook
    question: How do I turn a notification integration back on?
  phrasing_ops: 2
  slug: sematext-notifications-api
- baseURL: https://apps.sematext.com
  baseurl_source: declared
  description: The Reset Password API from Sematext — 1 operation(s) for reset password.
  name: Sematext Reset Password API
  phrasing_intents:
  - id: resetPasswordUsingPOST_1
    intent: Reset a forgotten password
    question: How do I get a password reset link for a user?
  phrasing_ops: 1
  slug: sematext-reset-password-api
- baseURL: https://apps.sematext.com
  baseurl_source: declared
  description: The Subscriptions API from Sematext — 7 operation(s) for subscriptions.
  name: Sematext Subscriptions API
  phrasing_intents:
  - id: toggleEnabledUsingPUT_1
    intent: Turn a subscription on or off
    question: How do I pause a subscription without deleting it?
  - id: deleteUsingDELETE_3
    intent: Delete a subscription
    question: How do I cancel a subscription permanently?
  - id: sendDashReportUsingPOST
    intent: Email a dashboard report
    question: How do I email a dashboard report to a list of recipients?
  - id: listUsingGET_2
    intent: List an app's subscriptions
    question: Which subscriptions are set up for my app?
  - id: createForDashUsingPOST_1
    intent: Schedule a dashboard report
    question: How do I schedule a dashboard to be emailed automatically?
  - id: updateForDashUsingPUT_1
    intent: Update a dashboard's scheduled report
    question: How do I change the frequency of a dashboard report?
  - id: createForAppUsingPOST_1
    intent: Schedule an app report
    question: How do I schedule an app to be emailed automatically?
  - id: updateForAppUsingPUT_1
    intent: Update an app's scheduled report
    question: How do I change the recipients of an app's scheduled report?
  phrasing_ops: 10
  slug: sematext-subscriptions-api
- baseURL: https://apps.sematext.com
  baseurl_source: declared
  description: The Tags API from Sematext — 3 operation(s) for tags.
  name: Sematext Tags API
  phrasing_intents:
  - id: getUsingGET
    intent: Get tag values for an app over time
    question: What values does a tag have across my apps over a date range?
  - id: getUsingGET_3
    intent: List tag values for an app
    question: Which values appear for a tag on my app?
  - id: getTagNamesUsingGET_1
    intent: List tag names for an app
    question: What tag names exist for my app?
  phrasing_ops: 3
  slug: sematext-tags-api
artifact_total: 24
common:
- group: other
  href: https://artifacts.apis.io/sematext/capabilities/sematext-capability-edges.yml
  title: Sematext Business Capability Map
  type: CapabilityMap
  url: capabilities/sematext-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/sematext/plans/sematext-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sematext-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/sematext/agentic-access/sematext-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sematext-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/sematext/rules/sematext-rules.yml
  title: ''
  type: Spectral
  url: rules/sematext-rules.yml
- group: design
  href: https://artifacts.apis.io/sematext/vocabulary/sematext-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/sematext-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/sematext/data-model/sematext-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sematext-data-model.yml
- group: design
  href: https://artifacts.apis.io/sematext/lifecycle/sematext-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/sematext-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/sematext/errors/sematext-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/sematext-problem-types.yml
- group: design
  href: https://artifacts.apis.io/sematext/conformance/sematext-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sematext-conformance.yml
- group: agent
  href: https://artifacts.apis.io/sematext/llms/sematext-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sematext-llms.txt
- group: other
  href: https://artifacts.apis.io/sematext/hosts/sematext-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sematext-hosts.yml
- group: other
  href: https://artifacts.apis.io/sematext/vendors/sematext-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sematext-vendors.yml
- group: build
  href: https://artifacts.apis.io/sematext/packages/sematext-packages.yml
  title: ''
  type: SDKs
  url: packages/sematext-packages.yml
- group: build
  href: https://artifacts.apis.io/sematext/packages/sematext-packages.yml
  title: ''
  type: Packages
  url: packages/sematext-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.sematext.com/
- group: auth
  href: https://artifacts.apis.io/sematext/authentication/sematext-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sematext-authentication.yml
- group: auth
  href: https://artifacts.apis.io/sematext/security/sematext-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sematext-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sematext.com
- group: docs
  title: ''
  type: Documentation
  url: https://sematext.com/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://apps.sematext.com/api-explorer
- group: start
  title: ''
  type: GettingStarted
  url: https://sematext.com/docs/logs/quick-start/
- group: operate
  title: ''
  type: Support
  url: https://sematext.com/support/
- group: company
  title: ''
  type: Blog
  url: https://sematext.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/sematext
- group: commercial
  title: ''
  type: Pricing
  url: https://sematext.com/pricing/
- group: start
  title: ''
  type: Login
  url: https://apps.sematext.com/ui/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sematext.com/legal/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sematext.com/legal/privacy/
- group: operate
  title: ''
  type: ChangeLog
  url: https://sematext.com/docs/changelog/
- group: commercial
  href: https://artifacts.apis.io/sematext/terms/sematext-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/sematext-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/sematext/privacy/sematext-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sematext-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/sematext/eligibility/sematext-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/sematext-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/sematext/ai-preferences/sematext-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/sematext-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/sematext/data-license/sematext-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/sematext-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/sematext/autofixer
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/sematext/sematext-otel-onboarding
created: '2026-10-13'
description: Sematext is an observability company offering Sematext Cloud, a SaaS platform for log management, infrastructure and application monitoring, tracing, synthetic monitoring and real user monitoring, with Elasticsearch-API-compatible log ingestion and search and professional Solr / Elasticsearch / OpenSearch support. Its Sematext Cloud REST API (v3) manages apps, tokens, alerts, subscriptions and billing, and is documented in a public Swagger API Explorer in US and EU regions.
finops:
- has_sources: true
  method: derived
  name: Sematext Finops
  primary_unit: host
  service_category: ''
  slug: sematext-finops
  template: false
image: https://sematext.com/wp-content/uploads/2024/10/apps.sematext.com_ui_synthetics_38609_monitors_652_runs_MacBook-Pro-_13-1.webp
layout: provider
modified: '2026-10-13'
name: Sematext
nav: Providers
network: true
overview: 'Sematext publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 17 APIs, including Alert Notifications API, Alerts API, App guests API, and 14 more. Tagged areas include Company, Observability, Monitoring, Logging, and Log Management.


  The Sematext catalog on APIs.io includes 1 Spectral governance ruleset.


  Sematext''s developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, pricing, and 29 more developer resources.'
plans:
- name: Sematext Plans Pricing
  plan_count: 17
  slug: sematext-plans-pricing
- name: Sematext Price Estimates
  plan_count: 0
  slug: sematext-price-estimates
random_paper: 35
rules:
- authorship: generated
  effective_rule_count: 52
  extends:
  - spectral:oas
  name: Sematext API Rules
  rule_count: 11
  severity_counts:
    error: 9
    hint: 0
    info: 1
    warn: 1
  slug: sematext-rules
score:
  band: developing
  composite: 54.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.1
  coverage:
    artifact_dirs: 34
    catalog_earned: 57.8
    catalog_earned_first_party: 12.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 22.0
    contract_quality: 45.0
    developer_ergonomics: 59.8
    discoverability: 73.2
    operational_transparency: 33.3
  previous_composite: 54.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 15
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/sematext/sematext-2026-11-03T143007.png
security:
- kind: authentication
  name: Sematext Authentication
  slug: sematext-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Sematext Domain Security
  slug: sematext-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: sematext
tags:
- Company
- Observability
- Monitoring
- Logging
- Log Management
- Elasticsearch
- Tracing
- Synthetic Monitoring
- OpenTelemetry
website: https://sematext.com
---
