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
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: platform
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 58
  human_in_the_loop: 1
  name: listmonk Agentic Access
  operation_count: 96
  slug: listmonk-agentic-access
  summary_line: 96 operations · 58 acting · 1 human-in-the-loop
api_count: 2
apis:
- baseURL: https://{listmonk_host}/api
  baseurl_source: declared
  description: The Bounces API from listmonk — 2 operation(s) for bounces.
  name: listmonk Bounces API
  phrasing_intents:
  - id: getBounces
    intent: List bounced emails
    question: Which emails bounced in a campaign?
  - id: deleteBounces
    intent: Delete bounce records
    question: How do I clear all bounce records?
  - id: getBounceById
    intent: Get a bounce record
    question: What happened to a specific bounced email?
  - id: deleteBounceById
    intent: Delete a bounce record
    question: How do I remove one bounce record?
  - id: deleteBounce
    intent: Delete a single bounce record
    question: Can I delete one bounce record by its bounce id?
  phrasing_ops: 5
  slug: listmonk-bounces-api
- baseURL: https://{listmonk_host}/api
  baseurl_source: declared
  description: The Campaigns API from listmonk — 8 operation(s) for campaigns.
  name: listmonk Campaigns API
  phrasing_intents:
  - id: getCampaigns
    intent: List email campaigns
    question: Which email campaigns have I sent?
  - id: createCampaign
    intent: Create an email campaign
    question: How do I create a new email campaign?
  - id: deleteCampaigns
    intent: Delete several campaigns at once
    question: Can I delete multiple campaigns in one request?
  - id: getCampaignById
    intent: Get one email campaign
    question: What are the details of a specific campaign?
  - id: updateCampaignById
    intent: Update an email campaign
    question: Can I change the subject or lists of an existing campaign?
  - id: deleteCampaignById
    intent: Delete one email campaign
    question: How do I delete a single campaign?
  - id: getRunningCampaignStats
    intent: Get stats for running campaigns
    question: What are the open and click stats for campaigns I'm currently sending?
  - id: getCampaignAnalytics
    intent: Get campaign view, link or bounce counts
    question: How many times were the links in my campaign clicked?
  phrasing_ops: 22
  slug: listmonk-campaigns-api
- baseURL: https://{listmonk_host}/api
  baseurl_source: declared
  description: The Import API from listmonk — 2 operation(s) for import.
  name: listmonk Import API
  phrasing_intents:
  - id: getImportSubscribers
    intent: Check the status of a subscriber import
    question: Has my bulk subscriber import finished?
  - id: importSubscribers
    intent: Import subscribers from a ZIP of CSV files
    question: How do I bulk import subscribers from a ZIP file of CSVs?
  - id: stopImportSubscribers
    intent: Stop a running subscriber import
    question: How do I stop a subscriber import that is still running?
  - id: getImportSubscriberLogs
    intent: Get logs from a running subscriber import
    question: Where can I see the logs of a subscriber import in progress?
  phrasing_ops: 4
  slug: listmonk-import-api
- baseURL: https://{listmonk_host}/api
  baseurl_source: declared
  description: The Lists API from listmonk — 3 operation(s) for lists.
  name: listmonk Lists API
  phrasing_intents:
  - id: getLists
    intent: List mailing lists
    question: Which mailing lists exist in my Listmonk instance?
  - id: createList
    intent: Create a mailing list
    question: How do I create a new mailing list?
  - id: deleteLists
    intent: Delete several mailing lists by ID
    question: Can I delete multiple mailing lists at once by their IDs?
  - id: getListById
    intent: Get a mailing list
    question: How do I look up one mailing list by ID?
  - id: updateListById
    intent: Update a mailing list
    question: How do I rename an existing mailing list?
  - id: deleteListById
    intent: Delete a mailing list
    question: How do I delete a single mailing list?
  - id: getPublicLists
    intent: List public subscription lists
    question: Which mailing lists can I show on a public subscription form?
  phrasing_ops: 7
  slug: listmonk-lists-api
- baseURL: https://{listmonk_host}/api
  baseurl_source: declared
  description: The Media API from listmonk — 2 operation(s) for media.
  name: listmonk Media API
  phrasing_intents:
  - id: getMedia
    intent: List uploaded media files
    question: Which media files have I uploaded to Listmonk?
  - id: uploadMedia
    intent: Upload a media file
    question: How do I upload an image or video to Listmonk?
  - id: getMediaById
    intent: Get an uploaded media file
    question: How do I fetch one uploaded media file by its ID?
  - id: deleteMediaById
    intent: Delete an uploaded media file
    question: How do I delete a media file I uploaded?
  - id: getMediaFile
    intent: Download an uploaded media file
    question: How do I download the actual file behind an uploaded media record?
  - id: deleteMedia
    intent: Delete an uploaded media file
    question: How do I remove an image or file I uploaded to Listmonk?
  phrasing_ops: 6
  slug: listmonk-media-api
- baseURL: https://{listmonk_host}/api
  baseurl_source: declared
  description: The Subscribers API from listmonk — 10 operation(s) for subscribers.
  name: listmonk Subscribers API
  phrasing_intents:
  - id: getSubscribers
    intent: List subscribers
    question: How do I get all the subscribers in my Listmonk list?
  - id: createSubscriber
    intent: Add a new subscriber
    question: How do I add a new person to my newsletter list?
  - id: deleteSubscriberByList
    intent: Delete subscribers by ID
    question: How do I remove a subscriber from a list by their ID?
  - id: getSubscriberById
    intent: Get a subscriber by ID
    question: What are the details of a single subscriber?
  - id: updateSubscriberById
    intent: Update a subscriber by ID
    question: How do I change a subscriber's email or status?
  - id: deleteSubscriberById
    intent: Delete a subscriber by ID
    question: How do I delete one subscriber from all lists?
  - id: manageSubscriberLists
    intent: Add or remove subscribers from lists
    question: How do I add a batch of subscribers to a list?
  - id: manageSubscriberListById
    intent: Add or remove subscribers from a list
    question: How do I add several subscribers to a list at once by the list's ID?
  phrasing_ops: 23
  slug: listmonk-subscribers-api
- baseURL: https://{listmonk_host}/api
  baseurl_source: declared
  description: The Templates API from listmonk — 5 operation(s) for templates.
  name: listmonk Templates API
  phrasing_intents:
  - id: getTemplates
    intent: List email templates
    question: What templates are available in my Listmonk instance?
  - id: createTemplate
    intent: Create an email template
    question: How do I create a new email template?
  - id: getTemplateById
    intent: Get an email template by id
    question: How do I fetch one template by its id?
  - id: updateTemplateById
    intent: Update an email template by id
    question: How do I change the subject line of an existing template?
  - id: deleteTemplateById
    intent: Delete an email template by id
    question: How do I delete a template I no longer use?
  - id: previewTemplate
    intent: Preview a template's HTML
    question: How do I see what a template will look like before saving it?
  - id: previewTemplateById
    intent: Preview a template by id
    question: How do I see the rendered HTML of a template I already have?
  - id: setDefaultTemplateById
    intent: Set a template as the default
    question: How do I make a template the default template?
  phrasing_ops: 13
  slug: listmonk-templates-api
- baseURL: https://{listmonk_host}/api
  baseurl_source: declared
  description: The Transactional API from listmonk — 1 operation(s) for transactional.
  name: listmonk Transactional API
  phrasing_intents:
  - id: transactWithSubscriber
    intent: Send a transactional message to a subscriber
    question: How do I send a one-off email to a subscriber through Listmonk?
  phrasing_ops: 1
  slug: listmonk-transactional-api
- baseURL: https://{listmonk_host}/api
  baseurl_source: declared
  description: Admin API
  name: listmonk Admin API
  phrasing_intents:
  - id: reloadApp
    intent: Restart the Listmonk app
    question: How do I restart the Listmonk app without redeploying?
  phrasing_ops: 1
  slug: listmonk-admin-api
- baseURL: https://{listmonk_host}/api
  baseurl_source: declared
  description: Logs API
  name: listmonk Logs API
  phrasing_intents:
  - id: getLogs
    intent: Read the log buffer
    question: What is in the log buffer?
  phrasing_ops: 1
  slug: listmonk-logs-api
- baseURL: https://{listmonk_host}/api
  baseurl_source: declared
  description: Maintenance API
  name: listmonk Maintenance API
  phrasing_intents:
  - id: deleteGCSubscribers
    intent: Delete orphaned or blocklisted subscribers
    question: How do I clean up subscribers that were orphaned or blocklisted?
  - id: deleteCampaignAnalyticsByType
    intent: Delete campaign analytics
    question: How do I clean up old campaign analytics?
  - id: deleteUnconfirmedSubscriptions
    intent: Delete unconfirmed subscriptions
    question: How do I remove subscriptions that never confirmed?
  phrasing_ops: 3
  slug: listmonk-maintenance-api
- baseURL: https://{listmonk_host}/api
  baseurl_source: declared
  description: Misc API
  name: listmonk Miscellaneous API
  phrasing_intents:
  - id: getHealthCheck
    intent: Check the server health
    question: Is the listmonk server up and responding?
  - id: getServerConfig
    intent: Get the server configuration
    question: What general server configuration does listmonk use?
  - id: getI18nLang
    intent: Get a language pack for the UI
    question: Can I fetch the JSON language pack for a given language code?
  - id: getDashboardCharts
    intent: Get chart data for the dashboard
    question: What data points does the dashboard use to render its charts?
  - id: getDashboardCounts
    intent: Get dashboard stats counts
    question: How many subscribers, campaigns and other counts does the dashboard show?
  phrasing_ops: 5
  slug: listmonk-miscellaneous-api
- baseURL: https://{listmonk_host}/api
  baseurl_source: declared
  description: Listmonk Public API
  name: listmonk Public API
  phrasing_intents:
  - id: getPublicLists
    intent: List public subscriber lists
    question: Which lists can I subscribe to from the public API?
  - id: handlePublicSubscription
    intent: Subscribe an email to public lists
    question: How do I subscribe an email to public lists over the public API?
  phrasing_ops: 2
  slug: listmonk-public-api
- baseURL: https://{listmonk_host}/api
  baseurl_source: declared
  description: Settings API
  name: listmonk Settings API
  phrasing_intents:
  - id: getSettings
    intent: Get the application settings
    question: What site name, logo and from email are set in listmonk?
  - id: updateSettings
    intent: Update the application settings
    question: How do I change the site name or from email?
  - id: testSMTPSettings
    intent: Test SMTP settings
    question: How do I check that my SMTP server settings work before sending emails?
  phrasing_ops: 3
  slug: listmonk-settings-api
artifact_total: 37
asyncapis:
- description: 'listmonk''s event surface is INGRESS, not egress: a listmonk instance receives bounce and complaint events, it does not emit webhooks to subscribers of its own. This document models the two documented '
  name: listmonk Bounce Webhooks
  slug: listmonk-bounce-webhooks-asyncapi
collections:
- collection_type: open
  name: listmonk Bounces API
  slug: open-listmonk-bounces-api
- collection_type: open
  name: listmonk Bounces Campaigns API
  slug: open-listmonk-campaigns-api
- collection_type: open
  name: listmonk Bounces Import API
  slug: open-listmonk-import-api
- collection_type: open
  name: listmonk Bounces Lists API
  slug: open-listmonk-lists-api
- collection_type: open
  name: listmonk Bounces Media API
  slug: open-listmonk-media-api
- collection_type: open
  name: listmonk Bounces Subscribers API
  slug: open-listmonk-subscribers-api
- collection_type: open
  name: listmonk Bounces Templates API
  slug: open-listmonk-templates-api
- collection_type: open
  name: listmonk Bounces Transactional API
  slug: open-listmonk-transactional-api
- collection_type: open
  name: listmonk API
  slug: open-listmonk
common:
- group: other
  href: https://artifacts.apis.io/listmonk/capabilities/listmonk-capability-edges.yml
  title: listmonk Business Capability Map
  type: CapabilityMap
  url: capabilities/listmonk-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/listmonk/agentic-access/listmonk-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/listmonk-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/listmonk/security/listmonk-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/listmonk-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/listmonk/authentication/listmonk-authentication.yml
  title: ''
  type: Authentication
  url: authentication/listmonk-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/knadh/listmonk
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/in/knadh
- group: company
  title: ''
  type: Website
  url: https://listmonk.app
- group: docs
  title: ''
  type: Documentation
  url: https://listmonk.app/docs/apis/apis/
- group: commercial
  href: https://artifacts.apis.io/listmonk/plans/listmonk-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/listmonk-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/listmonk/rate-limits/listmonk-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/listmonk-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/listmonk/finops/listmonk-finops.yml
  title: ''
  type: FinOps
  url: finops/listmonk-finops.yml
- group: docs
  href: https://artifacts.apis.io/listmonk/openapi/_original/listmonk-collections-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/listmonk-collections-openapi.yml
- group: other
  href: https://artifacts.apis.io/listmonk/overlays/listmonk-collections-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/listmonk-collections-overlay.yaml
- group: build
  href: https://artifacts.apis.io/listmonk/packages/listmonk-packages.yml
  title: ''
  type: Packages
  url: packages/listmonk-packages.yml
- group: agent
  href: https://artifacts.apis.io/listmonk/llms/listmonk-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/listmonk-llms.txt
- group: agent
  href: https://artifacts.apis.io/listmonk/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/listmonk/mcp/listmonk-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/listmonk-tool-crosswalk.yml
- group: docs
  href: https://artifacts.apis.io/listmonk/asyncapi/listmonk-bounce-webhooks-asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/listmonk-bounce-webhooks-asyncapi.yml
- group: design
  href: https://artifacts.apis.io/listmonk/asyncapi/listmonk-bounce-webhooks-asyncapi.yml
  title: ''
  type: Webhooks
  url: asyncapi/listmonk-bounce-webhooks-asyncapi.yml
- group: design
  href: https://artifacts.apis.io/listmonk/conventions/listmonk-conventions.yml
  title: ''
  type: Conventions
  url: conventions/listmonk-conventions.yml
- group: design
  href: https://artifacts.apis.io/listmonk/errors/listmonk-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/listmonk-problem-types.yml
- group: design
  href: https://artifacts.apis.io/listmonk/data-model/listmonk-data-model.yml
  title: ''
  type: DataModel
  url: data-model/listmonk-data-model.yml
- group: design
  href: https://artifacts.apis.io/listmonk/conformance/listmonk-conformance.yml
  title: ''
  type: Conformance
  url: conformance/listmonk-conformance.yml
- group: design
  href: https://artifacts.apis.io/listmonk/lifecycle/listmonk-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/listmonk-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/listmonk/changelog/listmonk-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/listmonk-changelog.yml
- group: build
  href: https://artifacts.apis.io/listmonk/cli/listmonk-cli.yml
  title: ''
  type: CLI
  url: cli/listmonk-cli.yml
- group: start
  href: https://artifacts.apis.io/listmonk/sandbox/listmonk-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/listmonk-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/listmonk/security/listmonk-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/listmonk-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://listmonk.app/docs/security-reports/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://listmonk.app/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://listmonk.app/docs/apis/apis/
- group: start
  title: ''
  type: GettingStarted
  url: https://listmonk.app/docs/installation/
- group: operate
  title: ''
  type: Support
  url: https://github.com/knadh/listmonk/issues
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/knadh/listmonk
- group: commercial
  title: ''
  type: License
  url: https://github.com/knadh/listmonk/blob/master/LICENSE
- group: start
  title: ''
  type: Demo
  url: https://demo.listmonk.app/
created: '2026-06-25'
description: listmonk is a free and open-source, self-hosted newsletter and mailing-list manager built in Go with a Vue front end. Every feature in the admin UI is backed by a documented REST API on the self-hosted instance (Basic auth with an API user and token) covering subscribers, lists, campaigns, templates, media, CSV import, transactional messages, and bounces. There is no hosted SaaS - users run their own instance.
finops:
- has_sources: true
  method: derived
  name: listmonk Finops
  primary_unit: ''
  service_category: ''
  slug: listmonk-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/listmonk.png
layout: provider
modified: '2026-08-13'
name: listmonk
nav: Providers
network: true
overview: 'listmonk publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Bounces API, Campaigns API, Import API, and 11 more. Tagged areas include Email, Newsletters, Mailing List, Marketing, and Transactional Email.


  The listmonk catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  listmonk''s developer surface includes authentication, documentation, changelog, CLI, sandbox, API reference, getting-started guide, and 29 more developer resources.'
plans:
- name: listmonk Plans Pricing
  plan_count: 1
  slug: listmonk-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 4
  name: listmonk Rate Limits
  slug: listmonk-rate-limits
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: listmonk API Rules
  rule_count: 58
  severity_counts:
    error: 48
    hint: 0
    info: 6
    warn: 4
  slug: listmonk-rules
score:
  band: developing
  composite: 49.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.31
      facet: regulatory
      mean: 20.4
      score: 18.3
      weight: 0.15
    - against: base
      contribution: 3.82
      facet: open_source
      score: 85.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.64
  coverage:
    artifact_dirs: 35
    catalog_earned: 61.5
    catalog_earned_first_party: 20.0
    catalog_gap: 53.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 48.4
    developer_ergonomics: 71.5
    discoverability: 65.0
    operational_transparency: 64.3
  open_source:
    applies: true
    score: 85.0
  previous_composite: 49.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 14
    mcp: third-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 18.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/listmonk/listmonk-2026-07-25T225325.png
security:
- kind: authentication
  name: listmonk Authentication
  slug: listmonk-authentication
  summary_line: http/apiKey · 2 schemes
- kind: domain-security
  name: listmonk Domain Security
  slug: listmonk-domain-security
  summary_line: TLSv1.3
- kind: vulnerability-disclosure
  name: listmonk Vulnerability Disclosure
  slug: listmonk-vulnerability-disclosure
  summary_line: no policy recorded
skill_count: 5
skills:
- name: listmonk-bounce-handling
  slug: listmonk-bounce-handling
  url: https://artifacts.apis.io/listmonk/skills/listmonk-bounce-handling.md
- name: listmonk-campaign-send
  slug: listmonk-campaign-send
  url: https://artifacts.apis.io/listmonk/skills/listmonk-campaign-send.md
- name: listmonk-import-and-segment
  slug: listmonk-import-and-segment
  url: https://artifacts.apis.io/listmonk/skills/listmonk-import-and-segment.md
- name: listmonk-subscriber-onboarding
  slug: listmonk-subscriber-onboarding
  url: https://artifacts.apis.io/listmonk/skills/listmonk-subscriber-onboarding.md
- name: listmonk-transactional-send
  slug: listmonk-transactional-send
  url: https://artifacts.apis.io/listmonk/skills/listmonk-transactional-send.md
slug: listmonk
tags:
- Email
- Newsletters
- Mailing List
- Marketing
- Transactional Email
- Campaigns
- Subscribers
- Bounce Handling
- Open Source
- Self-Hosted
- Go
- PostgreSQL
website: https://listmonk.app
---
