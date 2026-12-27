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
  - '{''url'': ''https://www.sparkpost.com/'', ''status'': 301, ''note'': ''declared website redirects to https://bird.com/products/email?sp=true — a different registrable domain (sparkpost.com -> bird.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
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
    event_surface_described: false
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
    pagination_ratio: partial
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
  score: 27.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 30
  human_in_the_loop: 0
  name: SparkPost Agentic Access
  operation_count: 79
  slug: sparkpost-agentic-access
  summary_line: 79 operations · 30 acting
api_count: 10
apis:
- baseURL: https://api.sparkpost.com/api/v1
  baseurl_source: declared
  description: The DKIM Keys API from SparkPost — 3 operation(s) for dkim keys.
  name: SparkPost DKIM Keys API
  phrasing_intents:
  - id: listDkimKeys
    intent: List DKIM keys for a sending domain
    question: Which DKIM keys are configured for my sending domain?
  - id: createDkimKey
    intent: Add a DKIM key to a sending domain
    question: How do I add a DKIM key so my domain can sign outbound mail?
  - id: getDkimKey
    intent: Get a DKIM key on a sending domain
    question: What selector and public key does a specific DKIM key use?
  - id: updateDkimKey
    intent: Update a DKIM key on a sending domain
    question: Can I change the selector on an existing DKIM key?
  - id: deleteDkimKey
    intent: Remove a DKIM key from a sending domain
    question: How do I remove a DKIM key from my sending domain?
  - id: verifyDkimKey
    intent: Verify a DKIM key is published in DNS
    question: Is my DKIM key published correctly in DNS?
  phrasing_ops: 6
  slug: sparkpost-dkim-keys-api
- baseURL: https://api.sparkpost.com/api/v1
  baseurl_source: declared
  conformant_ops: 1
  description: The Events API from SparkPost — 4 operation(s) for events.
  name: SparkPost Events API
  phrasing_intents:
  - id: searchMessageEvents
    intent: Search message-level delivery and engagement events
    question: How do I see which recipients opened or clicked my emails?
  - id: getMessageEventsDocumentation
    intent: Get message event field documentation
    question: What do the fields in a message event payload mean?
  - id: getMessageEventSamples
    intent: Get example message event payloads
    question: Can I see an example of a bounce event payload?
  - id: searchIngestEvents
    intent: Search data pipeline ingest events
    question: How do I check whether my inbound email batches were ingested?
  phrasing_ops: 4
  slug: sparkpost-events-api
- baseURL: https://api.sparkpost.com/api/v1
  baseurl_source: declared
  description: The Inbound Domains API from SparkPost — 2 operation(s) for inbound domains.
  name: SparkPost Inbound Domains API
  phrasing_intents:
  - id: createInboundDomain
    intent: Register an inbound domain
    question: How do I start receiving inbound email for a domain?
  - id: listInboundDomains
    intent: List inbound domains
    question: Which domains have inbound email set up for Relay webhooks?
  - id: getInboundDomain
    intent: Get an inbound domain
    question: What are the settings of one inbound domain?
  - id: deleteInboundDomain
    intent: Remove an inbound domain
    question: How do I stop receiving inbound email for a domain?
  phrasing_ops: 4
  slug: sparkpost-inbound-domains-api
- baseURL: https://api.sparkpost.com/api/v1
  baseurl_source: declared
  description: The Metrics API from SparkPost — 17 operation(s) for metrics.
  name: SparkPost Metrics API
  phrasing_intents:
  - id: getMetricsRoot
    intent: List the metrics API's endpoints
    question: What child endpoints does the SparkPost Metrics API offer?
  - id: getMetricsSummary
    intent: Get deliverability metrics across dimensions
    question: How many emails bounced across all my sending domains last week?
  - id: getQueryFiltersSchema
    intent: Get the query filter JSON schema
    question: What does the query_filters parameter accept for advanced filtering?
  - id: getMetricsByDomain
    intent: Get deliverability metrics by recipient domain
    question: How did my emails perform for each recipient domain?
  - id: getMetricsBySendingIP
    intent: Get deliverability metrics by sending IP
    question: Which sending IP had the best deliverability?
  - id: getMetricsByIPPool
    intent: Get deliverability metrics by IP pool
    question: How is deliverability trending for each IP pool?
  - id: getMetricsBySendingDomain
    intent: Get deliverability metrics by sending domain
    question: How are my sending domains performing in deliverability?
  - id: getMetricsBySubaccount
    intent: Get deliverability metrics by subaccount
    question: How is deliverability looking for each subaccount?
  phrasing_ops: 17
  slug: sparkpost-metrics-api
- baseURL: https://api.sparkpost.com/api/v1
  baseurl_source: declared
  description: The Recipient Lists API from SparkPost — 2 operation(s) for recipient lists.
  name: SparkPost Recipient Lists API
  phrasing_intents:
  - id: createRecipientList
    intent: Create a recipient list
    question: How do I store a list of recipients for a transmission?
  - id: listRecipientLists
    intent: List recipient lists
    question: Which recipient lists have I stored for transmissions?
  - id: getRecipientList
    intent: Retrieve a recipient list
    question: How do I look up one recipient list by ID?
  - id: updateRecipientList
    intent: Update a recipient list
    question: How do I change the recipients in a stored list?
  - id: deleteRecipientList
    intent: Delete a recipient list
    question: How do I delete a stored recipient list?
  phrasing_ops: 5
  slug: sparkpost-recipient-lists-api
- baseURL: https://api.sparkpost.com/api/v1
  baseurl_source: declared
  description: The Relay Webhooks API from SparkPost — 3 operation(s) for relay webhooks.
  name: SparkPost Relay Webhooks API
  phrasing_intents:
  - id: createRelayWebhook
    intent: Create an inbound email relay webhook
    question: How do I get inbound emails forwarded to my own server?
  - id: listRelayWebhooks
    intent: List inbound relay webhooks
    question: Which webhooks are set up to receive inbound emails?
  - id: getRelayWebhook
    intent: Get an inbound relay webhook
    question: What target and match does a specific relay webhook use?
  - id: updateRelayWebhook
    intent: Update an inbound relay webhook
    question: Can I change the URL an existing inbound email webhook posts to?
  - id: deleteRelayWebhook
    intent: Delete an inbound relay webhook
    question: How do I stop inbound emails being relayed to a URL?
  - id: validateRelayWebhook
    intent: Test an inbound relay webhook
    question: Is my inbound email webhook actually receiving test events?
  phrasing_ops: 6
  slug: sparkpost-relay-webhooks-api
- baseURL: https://api.sparkpost.com/api/v1
  baseurl_source: declared
  description: The Sending Domains API from SparkPost — 3 operation(s) for sending domains.
  name: SparkPost Sending Domains API
  phrasing_intents:
  - id: createSendingDomain
    intent: Add a sending domain
    question: How do I add a custom domain so I can send from it?
  - id: listSendingDomains
    intent: List sending domains
    question: Which sending domains have I added to SparkPost?
  - id: getSendingDomain
    intent: Get a sending domain's details
    question: What DKIM and MX status does a sending domain have?
  - id: updateSendingDomain
    intent: Update a sending domain
    question: Can I change the tracking domain on a sending domain?
  - id: deleteSendingDomain
    intent: Remove a sending domain
    question: How do I remove a sending domain I no longer use?
  - id: verifySendingDomain
    intent: Verify a sending domain
    question: How do I verify a sending domain by DKIM or CNAME?
  phrasing_ops: 6
  slug: sparkpost-sending-domains-api
- baseURL: https://api.sparkpost.com/api/v1
  baseurl_source: declared
  description: The Subaccounts API from SparkPost — 3 operation(s) for subaccounts.
  name: SparkPost Subaccounts API
  phrasing_intents:
  - id: createSubaccount
    intent: Create a subaccount
    question: How do I create a subaccount for a new customer?
  - id: listSubaccounts
    intent: List subaccounts
    question: Which subaccounts exist in my SparkPost account?
  - id: getSubaccountsSummary
    intent: Count subaccounts
    question: How many subaccounts do I have?
  - id: getSubaccount
    intent: Retrieve a subaccount
    question: What are the details of one subaccount?
  - id: updateSubaccount
    intent: Update a subaccount
    question: How do I change a subaccount's status?
  phrasing_ops: 5
  slug: sparkpost-subaccounts-api
- baseURL: https://api.sparkpost.com/api/v1
  baseurl_source: declared
  description: The Suppression List API from SparkPost — 3 operation(s) for suppression list.
  name: SparkPost Suppression List API
  phrasing_intents:
  - id: bulkUpsertSuppressions
    intent: Bulk insert or update suppressions
    question: How do I add up to 10,000 suppressed addresses in one request?
  - id: searchSuppressions
    intent: Search the suppression list
    question: Which email addresses have been suppressed for a given domain?
  - id: getSuppressionSummary
    intent: Get suppression counts by source
    question: How many addresses are suppressed overall and by source?
  - id: upsertSuppression
    intent: Suppress a single email address
    question: How do I suppress one email address from future mailings?
  - id: getSuppression
    intent: Check suppression status for one address
    question: Is a particular email address suppressed, and on which list?
  - id: deleteSuppression
    intent: Remove a suppression entry
    question: How do I lift a suppression so an address can receive mail again?
  phrasing_ops: 6
  slug: sparkpost-suppression-list-api
- baseURL: https://api.sparkpost.com/api/v1
  baseurl_source: declared
  description: The Templates API from SparkPost — 4 operation(s) for templates.
  name: SparkPost Templates API
  phrasing_intents:
  - id: createTemplate
    intent: Create an email template
    question: How do I create a new HTML email template with text and AMP parts?
  - id: listTemplates
    intent: List email templates
    question: What email templates have I saved in SparkPost?
  - id: getTemplate
    intent: Retrieve an email template
    question: How do I view the HTML and text parts of one saved template?
  - id: updateTemplate
    intent: Update an email template
    question: How do I edit the text or HTML of a template I already saved?
  - id: deleteTemplate
    intent: Delete an email template
    question: How do I permanently remove a saved template?
  - id: previewTemplate
    intent: Preview a template with substitution data
    question: How do I see what a saved template will look like with real substitution data?
  - id: previewInlineTemplate
    intent: Preview inline template content without saving
    question: Can I preview an email template without saving it as a template?
  phrasing_ops: 7
  slug: sparkpost-templates-api
- baseURL: https://api.sparkpost.com/api/v1
  baseurl_source: declared
  description: The Transmissions API from SparkPost — 2 operation(s) for transmissions.
  name: SparkPost Transmissions API
  phrasing_intents:
  - id: createTransmission
    intent: Send a transactional or marketing email
    question: How do I send a transactional email to a list of recipients?
  - id: deleteTransmissionsByCampaign
    intent: Delete scheduled transmissions by campaign
    question: How do I cancel all scheduled emails in a campaign?
  - id: getTransmission
    intent: Get a scheduled transmission (deprecated)
    question: Can I still look up a scheduled transmission by ID with the deprecated endpoint?
  - id: deleteTransmission
    intent: Delete a scheduled transmission (deprecated)
    question: How do I cancel one scheduled email with the deprecated endpoint?
  phrasing_ops: 4
  slug: sparkpost-transmissions-api
- baseURL: https://api.sparkpost.com/api/v1
  baseurl_source: declared
  conformant_ops: 0
  description: The Webhooks API from SparkPost — 6 operation(s) for webhooks.
  name: SparkPost Webhooks API
  phrasing_intents:
  - id: createWebhook
    intent: Create a webhook
    question: How do I get email events pushed to my server in real time?
  - id: listWebhooks
    intent: List webhooks
    question: Which webhooks are configured to receive email event notifications?
  - id: getWebhook
    intent: Get a webhook
    question: What URL and events does a particular webhook deliver to?
  - id: updateWebhook
    intent: Update a webhook
    question: Can I change the URL a webhook posts to?
  - id: deleteWebhook
    intent: Delete a webhook
    question: How do I stop email events from being pushed to a URL?
  - id: validateWebhook
    intent: Test a webhook's connectivity
    question: Is my webhook target reachable and receiving events?
  - id: getWebhookBatchStatus
    intent: Check recent webhook delivery batches
    question: Did my webhook receive the event batches I sent?
  - id: getWebhookEventsDocumentation
    intent: Get webhook event type documentation
    question: Which event types can be delivered to a webhook?
  phrasing_ops: 9
  slug: sparkpost-webhooks-api
artifact_total: 39
collections:
- collection_type: open
  name: SparkPost Events DKIM Keys API
  slug: open-sparkpost-dkim-keys-api
- collection_type: open
  name: SparkPost DKIM Keys Events API
  slug: open-sparkpost-events-api
- collection_type: open
  name: SparkPost Events DKIM Keys Inbound Domains API
  slug: open-sparkpost-inbound-domains-api
- collection_type: open
  name: SparkPost Events DKIM Keys Metrics API
  slug: open-sparkpost-metrics-api
- collection_type: open
  name: SparkPost Events DKIM Keys Recipient Lists API
  slug: open-sparkpost-recipient-lists-api
- collection_type: open
  name: SparkPost Events DKIM Keys Relay Webhooks API
  slug: open-sparkpost-relay-webhooks-api
- collection_type: open
  name: SparkPost Events DKIM Keys Sending Domains API
  slug: open-sparkpost-sending-domains-api
- collection_type: open
  name: SparkPost Events DKIM Keys Subaccounts API
  slug: open-sparkpost-subaccounts-api
- collection_type: open
  name: SparkPost Events DKIM Keys Suppression List API
  slug: open-sparkpost-suppression-list-api
- collection_type: open
  name: SparkPost Events DKIM Keys Templates API
  slug: open-sparkpost-templates-api
- collection_type: open
  name: SparkPost Events DKIM Keys Transmissions API
  slug: open-sparkpost-transmissions-api
- collection_type: open
  name: SparkPost Events DKIM Keys Webhooks API
  slug: open-sparkpost-webhooks-api
common:
- group: other
  href: https://artifacts.apis.io/sparkpost/capabilities/sparkpost-capability-edges.yml
  title: SparkPost Business Capability Map
  type: CapabilityMap
  url: capabilities/sparkpost-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/sparkpost/agentic-access/sparkpost-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sparkpost-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/sparkpost/security/sparkpost-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/sparkpost-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/sparkpost/security/sparkpost-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sparkpost-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/sparkpost/authentication/sparkpost-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sparkpost-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.sparkpost.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.sparkpost.com/api/
- group: start
  title: ''
  type: GettingStarted
  url: https://support.sparkpost.com/docs/getting-started/getting-started-sparkpost
- group: docs
  title: ''
  type: SupportDocumentation
  url: https://support.sparkpost.com/docs
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/SparkPost
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/sparkpost
- group: other
  title: ''
  type: X
  url: https://x.com/sparkpost
- group: company
  title: ''
  type: Blog
  url: https://www.sparkpost.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.sparkpost.com/pricing/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.sparkpost.com/
- group: build
  title: ''
  type: SDKNodejs
  url: https://github.com/SparkPost/node-sparkpost
- group: build
  title: ''
  type: SDKPython
  url: https://github.com/SparkPost/python-sparkpost
- group: build
  title: ''
  type: SDKPHP
  url: https://github.com/SparkPost/php-sparkpost
- group: build
  title: ''
  type: SDKJava
  url: https://github.com/SparkPost/java-sparkpost
- group: build
  title: ''
  type: SDKGo
  url: https://github.com/SparkPost/gosparkpost
- group: build
  title: ''
  type: SDKElixir
  url: https://github.com/SparkPost/elixir-sparkpost
- group: build
  title: ''
  type: PostmanCollection
  url: https://github.com/SparkPost/postman-collection
- group: commercial
  href: https://artifacts.apis.io/sparkpost/plans/sparkpost-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sparkpost-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/sparkpost/rate-limits/sparkpost-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sparkpost-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/sparkpost/finops/sparkpost-finops.yml
  title: ''
  type: FinOps
  url: finops/sparkpost-finops.yml
created: 2026-06-13
description: SparkPost (now part of Bird) is the world's leading email delivery platform, providing a REST API for sending transactional and marketing emails, managing templates, tracking analytics, handling suppressions, and processing inbound email. Trusted by enterprises such as The New York Times, Adobe, and Zillow, SparkPost delivers billions of emails daily with advanced analytics, A/B testing, and real-time event streams via webhooks.
examples:
- key_count: 3
  name: SparkPost Create Webhook Example
  slug: sparkpost-create-webhook-example
- key_count: 3
  name: SparkPost Send Email Example
  slug: sparkpost-send-email-example
- key_count: 3
  name: SparkPost Suppression Bulk Example
  slug: sparkpost-suppression-bulk-example
finops:
- has_sources: false
  method: generated
  name: SparkPost Finops
  primary_unit: ''
  service_category: ''
  slug: sparkpost-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/sparkpost.png
json_schemas:
- name: SparkPost Suppression Entry
  property_count: 7
  slug: sparkpost-suppression-entry
- name: SparkPost Transmission
  property_count: 8
  slug: sparkpost-transmission
- name: SparkPost Webhook
  property_count: 12
  slug: sparkpost-webhook
jsonld:
- class_count: 16
  name: Sparkpost Context
  property_count: 40
  slug: sparkpost-context
layout: provider
modified: '2026-06-13'
name: SparkPost
nav: Providers
network: true
overview: 'SparkPost publishes 10 API contracts, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including DKIM Keys API, Events API, Inbound Domains API, and 9 more. Tagged areas include Email, Transactional Email, Marketing Email, Email Delivery, and SMTP.


  The SparkPost catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  SparkPost''s developer surface includes authentication, documentation, getting-started guide, engineering blog, pricing, and 20 more developer resources.'
plans:
- name: SparkPost Plans Pricing
  plan_count: 3
  slug: sparkpost-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 1
  name: SparkPost Rate Limits
  slug: sparkpost-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: SparkPost — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: sparkpost-jsonschema-spectral-rules
score:
  band: thin
  composite: 38.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.43
      facet: regulatory
      mean: 15.1
      score: 24.6
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 35.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.68
  coverage:
    artifact_dirs: 21
    catalog_earned: 59.3
    catalog_earned_first_party: 0.0
    catalog_gap: 55.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 9.8
    contract_quality: 66.8
    developer_ergonomics: 25.6
    discoverability: 71.4
    operational_transparency: 33.3
  previous_composite: 38.7
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 12
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/sparkpost/sparkpost-2026-06-20T194256.png
security:
- kind: authentication
  name: SparkPost Authentication
  slug: sparkpost-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: SparkPost Domain Security
  slug: sparkpost-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: SparkPost Vulnerability Disclosure
  slug: sparkpost-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
slug: sparkpost
tags:
- Email
- Transactional Email
- Marketing Email
- Email Delivery
- SMTP
- Webhook
- Analytics
- Templates
- Suppression
website: https://www.sparkpost.com/
---
