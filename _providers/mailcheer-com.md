---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: partial
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 64.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 21
  human_in_the_loop: 0
  name: mailcheer-com Agentic Access
  operation_count: 37
  slug: mailcheer-com-agentic-access
  summary_line: 37 operations · 21 acting
api_count: 1
apis:
- baseURL: https://mailcheer.com
  baseurl_source: declared
  description: Drafts, sending and statistics.
  name: mailcheer-com Campaigns API
  phrasing_intents:
  - id: listCampaigns
    intent: List email campaigns
    question: Which email campaigns have I created?
  - id: createCampaign
    intent: Create a draft email campaign
    question: How do I start a new email campaign without sending it yet?
  - id: getCampaign
    intent: Get a campaign's status and stats
    question: Has my campaign been sent yet, and what are its open and click rates?
  - id: updateCampaign
    intent: Edit a draft campaign
    question: How do I change the subject or sender of a campaign draft?
  - id: deleteCampaign
    intent: Delete a draft campaign
    question: Can I delete a campaign draft before it goes out?
  - id: getCampaignStats
    intent: Get a campaign's full report
    question: What were the open and click rates for my sent campaign?
  - id: listCampaignRecipients
    intent: List recipients of a campaign
    question: Who opened, clicked or unsubscribed from my campaign?
  - id: sendCampaign
    intent: Send a campaign to its audience
    question: How do I send a campaign to all subscribers of its audience?
  phrasing_ops: 9
  slug: mailcheer-com-campaigns-api
- baseURL: https://mailcheer.com
  baseurl_source: declared
  description: Individual sends and their status.
  name: mailcheer-com Emails API
  phrasing_intents:
  - id: sendEmail
    intent: Send an email
    question: How do I send a newsletter to a list of subscribers?
  - id: getEmail
    intent: Check the status of an email
    question: Has my sent email been delivered yet?
  - id: verifyEmails
    intent: Check addresses before sending
    question: Can I check whether a list of addresses is deliverable before sending?
  phrasing_ops: 3
  slug: mailcheer-com-emails-api
- baseURL: https://mailcheer.com
  baseurl_source: declared
  description: The people signed up to your lists.
  name: mailcheer-com Subscribers API
  phrasing_intents:
  - id: listSubscribers
    intent: List subscribers
    question: How do I get the email addresses of all my subscribers?
  - id: upsertSubscriber
    intent: Add or update a subscriber
    question: How do I add a new subscriber to my list?
  - id: batchSubscribers
    intent: Add or update many subscribers at once
    question: Can I import a batch of subscribers in one call?
  - id: getSubscriber
    intent: Get one subscriber
    question: How do I look up a single subscriber's record?
  - id: unsubscribeSubscriber
    intent: Unsubscribe a subscriber
    question: How do I unsubscribe someone so they stop receiving campaigns?
  - id: tagSubscriber
    intent: Add or remove tags on one subscriber
    question: How do I tag a single subscriber without resubscribing them?
  - id: eraseSubscriber
    intent: Erase a subscriber under GDPR
    question: How do I erase a subscriber's record under GDPR?
  - id: listTags
    intent: List subscriber tags
    question: What tags exist in my workspace?
  phrasing_ops: 11
  slug: mailcheer-com-subscribers-api
- baseURL: https://mailcheer.com
  baseurl_source: declared
  description: Addresses that will receive nothing further.
  name: mailcheer-com Suppression API
  phrasing_intents:
  - id: listSuppressions
    intent: List suppressed email addresses
    question: Which email addresses are suppressed from receiving my campaigns?
  - id: createSuppression
    intent: Suppress an email address
    question: How do I stop a customer's email from ever receiving my campaigns again?
  phrasing_ops: 2
  slug: mailcheer-com-suppression-api
- baseURL: https://mailcheer.com
  baseurl_source: declared
  description: Mailcheer calls YOUR service when something happens.
  name: mailcheer-com Webhooks API
  phrasing_intents:
  - id: listWebhooks
    intent: List webhook subscriptions
    question: Which webhook subscriptions have I set up?
  - id: createWebhook
    intent: Create a webhook subscription
    question: How do I receive notifications when a customer subscribes?
  - id: getWebhook
    intent: Get a webhook subscription with its secret
    question: Where do I find the secret used to verify webhook signatures?
  - id: updateWebhook
    intent: Update a webhook subscription
    question: Can I change the URL a webhook sends to?
  - id: deleteWebhook
    intent: Delete a webhook subscription
    question: How do I stop a webhook from sending notifications?
  - id: testWebhook
    intent: Send a test event to a webhook
    question: Can I check my service receives webhook events before going live?
  - id: listWebhookDeliveries
    intent: List a webhook's delivery log
    question: Why isn't my service receiving webhook events?
  - id: replayWebhookDelivery
    intent: Replay a webhook delivery
    question: Can I resend an old webhook delivery to my service?
  phrasing_ops: 8
  slug: mailcheer-com-webhooks-api
- baseURL: https://mailcheer.com
  baseurl_source: declared
  conformant_ops: 0
  description: Who the key belongs to.
  name: mailcheer-com Workspace API
  phrasing_intents:
  - id: getApiMap
    intent: List the API endpoints and permissions
    question: Which endpoints does the Mailchimp API have, and what permissions do they need?
  - id: getTrackingDomain
    intent: Get the workspace's tracking domain
    question: What tracking domain is my workspace using for links and pixels?
  - id: createTrackingDomain
    intent: Set the workspace's tracking domain
    question: How do I make my own domain the tracking domain for links and pixels?
  - id: getAccount
    intent: Check my workspace's usage and limits
    question: How many emails have I sent this month and how many remain?
  phrasing_ops: 4
  slug: mailcheer-com-workspace-api
artifact_total: 33
asyncapis:
- description: ''
  name: Mailcheer Com Webhooks
  slug: mailcheer-com-webhooks
common:
- group: other
  href: https://artifacts.apis.io/mailcheer-com/capabilities/mailcheer-com-capability-edges.yml
  title: mailcheer-com Business Capability Map
  type: CapabilityMap
  url: capabilities/mailcheer-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/mailcheer-com/agentic-access/mailcheer-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/mailcheer-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/mailcheer-com/plans/mailcheer-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mailcheer-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/mailcheer-com/rules/mailcheer-com-rules.yml
  title: ''
  type: Spectral
  url: rules/mailcheer-com-rules.yml
- group: design
  href: https://artifacts.apis.io/mailcheer-com/json-ld/mailcheer-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/mailcheer-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/mailcheer-com/vocabulary/mailcheer-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/mailcheer-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/mailcheer-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/mailcheer-com/asyncapi/mailcheer-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/mailcheer-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/mailcheer-com/data-model/mailcheer-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/mailcheer-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/mailcheer-com/conventions/mailcheer-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/mailcheer-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/mailcheer-com/conventions/mailcheer-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/mailcheer-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/mailcheer-com/authentication/mailcheer-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mailcheer-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/mailcheer-com/errors/mailcheer-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/mailcheer-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/mailcheer-com/conformance/mailcheer-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mailcheer-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/mailcheer-com/llms/mailcheer-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mailcheer-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/mailcheer-com/well-known/mailcheer-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mailcheer-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/mailcheer-com/hosts/mailcheer-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mailcheer-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/mailcheer-com/vendors/mailcheer-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mailcheer-com-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://mailcheer.com/security
- group: operate
  title: ''
  type: ChangeLog
  url: https://mailcheer.com/changelog
- group: docs
  title: ''
  type: APIReference
  url: https://mailcheer.com/docs/api
- group: auth
  href: https://artifacts.apis.io/mailcheer-com/security/mailcheer-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mailcheer-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mailcheer.com/
- group: docs
  title: ''
  type: Documentation
  url: https://mailcheer.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://mailcheer.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://mailcheer.com/signup
- group: operate
  title: ''
  type: Support
  url: https://mailcheer.com/status
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mailcheer.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mailcheer.com/privacy
- group: commercial
  href: https://artifacts.apis.io/mailcheer-com/terms/mailcheer-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/mailcheer-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/mailcheer-com/privacy/mailcheer-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/mailcheer-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/mailcheer-com/eligibility/mailcheer-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/mailcheer-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/mailcheer-com/ai-preferences/mailcheer-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/mailcheer-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/mailcheer-com/data-license/mailcheer-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/mailcheer-com-data-license.yml
created: '2026-10-30'
description: Mailcheer provides free newsletter software with a robust API and MCP server, enabling developers and marketers to create, manage, and send AI‑enhanced newsletters. The platform offers campaign editors, templates, deliverability analytics, subscriber segmentation, and integrations for e‑commerce, real‑estate, and SaaS businesses. With AI writing assistance and a comprehensive developer portal, Mailcheer supports automated newsletter workflows and custom applications via its RESTful API.
finops:
- has_sources: true
  method: derived
  name: mailcheer-com Finops
  primary_unit: subscription
  service_category: ''
  slug: mailcheer-com-finops
  template: false
image: https://mailcheer.com/og-en.png
json_schemas:
- name: Account
  property_count: 10
  slug: mailcheer-com-account
- name: CampaignRequest
  property_count: 8
  slug: mailcheer-com-campaign-request
- name: CampaignStats
  property_count: 8
  slug: mailcheer-com-campaign-stats
- name: CampaignUpdate
  property_count: 8
  slug: mailcheer-com-campaign-update
- name: EmailDetail
  property_count: 20
  slug: mailcheer-com-email-detail
- name: EmailRequest
  property_count: 16
  slug: mailcheer-com-email-request
- name: Liste
  property_count: 4
  slug: mailcheer-com-liste
- name: SubscriberBatchResult
  property_count: 3
  slug: mailcheer-com-subscriber-batch-result
- name: SubscriberRequest
  property_count: 8
  slug: mailcheer-com-subscriber-request
- name: SubscriberResult
  property_count: 6
  slug: mailcheer-com-subscriber-result
- name: Subscriber
  property_count: 13
  slug: mailcheer-com-subscriber
- name: Suppression
  property_count: 5
  slug: mailcheer-com-suppression
- name: TagUpdate
  property_count: 6
  slug: mailcheer-com-tag-update
- name: WebhookDelivery
  property_count: 13
  slug: mailcheer-com-webhook-delivery
- name: WebhookRequest
  property_count: 3
  slug: mailcheer-com-webhook-request
- name: Webhook
  property_count: 9
  slug: mailcheer-com-webhook
jsonld:
- class_count: 29
  name: Mailcheer Com Context
  property_count: 109
  slug: mailcheer-com-context
layout: provider
modified: '2026-10-30'
name: mailcheer-com
nav: Providers
network: true
overview: 'mailcheer-com publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Campaigns API, Emails API, Subscribers API, and 3 more. Tagged areas include Company, Newsletters, Marketing, and Artificial Intelligence.


  The mailcheer-com catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  mailcheer-com''s developer surface includes authentication, changelog, API reference, documentation, pricing, signup flow, support, and 27 more developer resources.'
plans:
- name: mailcheer-com Plans Pricing
  plan_count: 4
  slug: mailcheer-com-plans-pricing
random_paper: 22
rules:
- authorship: generated
  effective_rule_count: 58
  extends:
  - spectral:oas
  name: mailcheer-com API Rules
  rule_count: 17
  severity_counts:
    error: 13
    hint: 0
    info: 1
    warn: 3
  slug: mailcheer-com-rules
score:
  band: strong
  composite: 60.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.28
      facet: regulatory
      mean: 15.1
      score: 23.6
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 56.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.36
  coverage:
    artifact_dirs: 35
    catalog_earned: 72.8
    catalog_earned_first_party: 12.0
    catalog_gap: 42.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 22.0
    contract_quality: 79.6
    developer_ergonomics: 34.3
    discoverability: 64.3
    operational_transparency: 31.0
  previous_composite: 60.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/mailcheer-com/mailcheer-com-2026-11-03T135239.png
security:
- kind: authentication
  name: mailcheer-com Authentication
  slug: mailcheer-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: mailcheer-com Domain Security
  slug: mailcheer-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: mailcheer-com-create-and-send-campaign
  slug: mailcheer-com-create-and-send-campaign
  url: https://artifacts.apis.io/mailcheer-com/skills/mailcheer-com-create-and-send-campaign.md
- name: mailcheer-com-create-test-webhook
  slug: mailcheer-com-create-test-webhook
  url: https://artifacts.apis.io/mailcheer-com/skills/mailcheer-com-create-test-webhook.md
- name: mailcheer-com-upsert-and-tag-subscriber
  slug: mailcheer-com-upsert-and-tag-subscriber
  url: https://artifacts.apis.io/mailcheer-com/skills/mailcheer-com-upsert-and-tag-subscriber.md
slug: mailcheer-com
tags:
- Company
- Newsletters
- Marketing
- Artificial Intelligence
website: https://mailcheer.com/
---
