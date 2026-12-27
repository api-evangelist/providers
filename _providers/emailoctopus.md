---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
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
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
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
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 15
  human_in_the_loop: 0
  name: EmailOctopus Agentic Access
  operation_count: 25
  slug: emailoctopus-agentic-access
  summary_line: 25 operations · 15 acting
api_count: 1
apis:
- baseURL: https://api.emailoctopus.com
  baseurl_source: declared
  description: Enqueue an existing contact into an EmailOctopus automation. Write-only — the v2 API exposes no operation to list or read automations, so the automation id must come from the dashboard. 1 operation(s)
  name: EmailOctopus Automation API
  phrasing_intents:
  - id: api_automations_automation_idqueue_post
    intent: Start an automation for a contact
    question: How do I kick off an automation for a specific contact?
  phrasing_ops: 1
  slug: emailoctopus-automation-api
- baseURL: https://api.emailoctopus.com
  baseurl_source: declared
  description: 'Read campaigns and their three report projections — summary counters, per-link clicks, and per-contact engagement rows. Read-only: campaigns cannot be created, scheduled or sent through the v2 API. 5 '
  name: EmailOctopus Campaign API
  phrasing_intents:
  - id: api_campaigns_get
    intent: List all email campaigns
    question: Which email campaigns have I sent?
  - id: api_campaigns_campaign_id_get
    intent: Get one email campaign
    question: What are the settings of a specific campaign?
  - id: api_campaigns_campaign_idreports_get
    intent: List a campaign's contact report
    question: Which contacts opened or clicked a campaign?
  - id: api_campaigns_campaign_idreportslinks_get
    intent: Report links from a campaign
    question: Which links did subscribers click in a campaign?
  - id: api_campaigns_campaign_idreportssummary_get
    intent: Get a campaign's summary report
    question: How many emails did a campaign send, open and click?
  phrasing_ops: 5
  slug: emailoctopus-campaign-api
- baseURL: https://api.emailoctopus.com
  baseurl_source: declared
  description: 'Manage subscribers on a list: create, read, update, delete, upsert by email address, and update many at once through the batch endpoint. The upsert (PUT /lists/{list_id}/contacts) is the safe-retry pa'
  name: EmailOctopus Contact API
  phrasing_intents:
  - id: api_lists_list_idcontacts_get
    intent: List contacts on a list
    question: Which contacts are on a particular list?
  - id: api_lists_list_idcontacts_put
    intent: Upsert a contact on a list
    question: How do I add a new contact to a list or update an existing one?
  - id: api_lists_list_idcontacts_post
    intent: Add a contact to a list
    question: How do I add a new subscriber to a list?
  - id: api_lists_list_idcontactsbatch_put
    intent: Update many contacts on a list
    question: Can I update several contacts on a list in one request?
  - id: api_lists_list_idcontacts_contact_id_get
    intent: Get a contact on a list
    question: What are the details of one contact on a list?
  - id: api_lists_list_idcontacts_contact_id_put
    intent: Update a contact on a list
    question: How do I change a contact's status or tags on a list?
  - id: api_lists_list_idcontacts_contact_id_delete
    intent: Delete a contact from a list
    question: How do I remove a contact from a list?
  phrasing_ops: 7
  slug: emailoctopus-contact-api
- baseURL: https://api.emailoctopus.com
  baseurl_source: declared
  description: 'Define the per-list custom fields contact records are written against. Fields are keyed by a stable tag slug and typed text, number or date, with optional choices and a fallback value. 3 operation(s) '
  name: EmailOctopus Field API
  phrasing_intents:
  - id: api_lists_list_idfields_post
    intent: Create a custom field on a list
    question: How do I add a custom field to a subscriber list?
  - id: api_lists_list_idfields_tag_put
    intent: Update a custom field
    question: How do I rename a custom field on a list?
  - id: api_lists_list_idfields_tag_delete
    intent: Delete a custom field
    question: How do I remove a custom field from a list?
  phrasing_ops: 3
  slug: emailoctopus-field-api
- baseURL: https://api.emailoctopus.com
  baseurl_source: declared
  description: 'Create and manage subscriber lists, the aggregate root of the EmailOctopus data model. Fields, tags and contacts are all owned by a list and addressed through list-scoped paths. 5 operation(s) in the '
  name: EmailOctopus List API
  phrasing_intents:
  - id: api_lists_get
    intent: List all contact lists
    question: What contact lists do I have in EmailOctopus?
  - id: api_lists_post
    intent: Create a contact list
    question: How do I create a new contact list?
  - id: api_lists_list_id_get
    intent: Get a contact list
    question: What are the details of one contact list?
  - id: api_lists_list_id_put
    intent: Rename a contact list
    question: How do I rename an existing contact list?
  - id: api_lists_list_id_delete
    intent: Delete a contact list
    question: How do I delete a contact list?
  phrasing_ops: 5
  slug: emailoctopus-list-api
- baseURL: https://api.emailoctopus.com
  baseurl_source: declared
  description: Create, rename, delete and list the tags used to segment contacts on a list. Tags are keyed by slug rather than an id. 4 operation(s) in the EmailOctopus v2 OpenAPI 3.1.0.
  name: EmailOctopus Tag API
  phrasing_intents:
  - id: api_lists_list_idtags_get
    intent: List a list's tags
    question: What tags are set on a subscriber list?
  - id: api_lists_list_idtags_post
    intent: Create a tag on a list
    question: How do I create a new tag on a subscriber list?
  - id: api_lists_list_idtags_tag_put
    intent: Rename a tag on a list
    question: Can I rename an existing tag on a list?
  - id: api_lists_list_idtags_tag_delete
    intent: Delete a tag from a list
    question: How do I remove a tag from a subscriber list?
  phrasing_ops: 4
  slug: emailoctopus-tag-api
artifact_total: 26
asyncapis:
- description: ''
  name: Emailoctopus Webhooks
  slug: emailoctopus-webhooks
collections:
- collection_type: open
  name: EmailOctopus v2 Automation API
  slug: open-emailoctopus-automation-api
- collection_type: open
  name: EmailOctopus v2 Automation Campaign API
  slug: open-emailoctopus-campaign-api
- collection_type: open
  name: EmailOctopus v2 Automation Contact API
  slug: open-emailoctopus-contact-api
- collection_type: open
  name: EmailOctopus v2 Automation Field API
  slug: open-emailoctopus-field-api
- collection_type: open
  name: EmailOctopus v2 Automation List API
  slug: open-emailoctopus-list-api
- collection_type: open
  name: EmailOctopus v2 Automation Tag API
  slug: open-emailoctopus-tag-api
- collection_type: open
  name: EmailOctopus v2 API
  slug: open-emailoctopus
common:
- group: other
  href: https://artifacts.apis.io/emailoctopus/capabilities/emailoctopus-capability-edges.yml
  title: EmailOctopus Business Capability Map
  type: CapabilityMap
  url: capabilities/emailoctopus-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/emailoctopus/agentic-access/emailoctopus-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/emailoctopus-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/emailoctopus/security/emailoctopus-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/emailoctopus-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/emailoctopus/authentication/emailoctopus-authentication.yml
  title: ''
  type: Authentication
  url: authentication/emailoctopus-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/emailoctopus
- group: company
  title: ''
  type: Website
  url: https://emailoctopus.com
- group: docs
  title: ''
  type: Documentation
  url: https://emailoctopus.com/api-documentation/v2
- group: commercial
  href: https://artifacts.apis.io/emailoctopus/plans/emailoctopus-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/emailoctopus-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/emailoctopus/rate-limits/emailoctopus-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/emailoctopus-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/emailoctopus/finops/emailoctopus-finops.yml
  title: ''
  type: FinOps
  url: finops/emailoctopus-finops.yml
- group: docs
  href: https://artifacts.apis.io/emailoctopus/openapi/_original/emailoctopus-v2-openapi.json
  title: ''
  type: OpenAPI
  url: openapi/_original/emailoctopus-v2-openapi.json
- group: build
  href: https://artifacts.apis.io/emailoctopus/packages/emailoctopus-packages.yml
  title: ''
  type: Packages
  url: packages/emailoctopus-packages.yml
- group: agent
  href: https://artifacts.apis.io/emailoctopus/llms/emailoctopus-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/emailoctopus-llms.txt
- group: design
  href: https://artifacts.apis.io/emailoctopus/conventions/emailoctopus-conventions.yml
  title: ''
  type: Conventions
  url: conventions/emailoctopus-conventions.yml
- group: design
  href: https://artifacts.apis.io/emailoctopus/errors/emailoctopus-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/emailoctopus-problem-types.yml
- group: design
  href: https://artifacts.apis.io/emailoctopus/data-model/emailoctopus-data-model.yml
  title: ''
  type: DataModel
  url: data-model/emailoctopus-data-model.yml
- group: design
  href: https://artifacts.apis.io/emailoctopus/conformance/emailoctopus-conformance.yml
  title: ''
  type: Conformance
  url: conformance/emailoctopus-conformance.yml
- group: design
  href: https://artifacts.apis.io/emailoctopus/lifecycle/emailoctopus-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/emailoctopus-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.emailoctopus.com
- group: design
  href: https://artifacts.apis.io/emailoctopus/asyncapi/emailoctopus-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/emailoctopus-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/emailoctopus/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/emailoctopus/components/emailoctopus-components.yml
  title: ''
  type: Components
  url: components/emailoctopus-components.yml
- group: docs
  title: ''
  type: APIReference
  url: https://emailoctopus.com/api-documentation/v2
- group: start
  title: ''
  type: GettingStarted
  url: https://emailoctopus.com/api-documentation/v2#section/Authentication
- group: operate
  title: ''
  type: Support
  url: https://help.emailoctopus.com
- group: company
  title: ''
  type: Blog
  url: https://emailoctopus.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://emailoctopus.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://emailoctopus.com/account/sign-up
- group: commercial
  title: ''
  type: TermsOfService
  url: https://emailoctopus.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://emailoctopus.com/legal/privacy
- group: build
  title: ''
  type: Integrations
  url: https://emailoctopus.com/integrations
- group: commercial
  href: https://artifacts.apis.io/emailoctopus/terms/emailoctopus-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/emailoctopus-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/emailoctopus/privacy/emailoctopus-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/emailoctopus-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/emailoctopus/eligibility/emailoctopus-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/emailoctopus-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/emailoctopus/ai-preferences/emailoctopus-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/emailoctopus-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/emailoctopus/data-license/emailoctopus-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/emailoctopus-data-license.yml
created: '2026-06-25'
description: EmailOctopus is an affordable email-marketing platform for newsletters, campaigns, automations and audience management, built on a low-cost sending model that undercuts the incumbent ESPs. Its v2 REST API is served from a single host, https://api.emailoctopus.com, with no version segment in the path, and is authenticated with a Bearer API key. The API covers subscriber lists, contacts, per-list custom fields and tags, campaigns and three campaign report projections, plus an operation to enqueue a contact into an automation. EmailOctopus publishes a real OpenAPI 3.1.0 document (25 operations, 19 schemas) at its v2 reference URL, documents an RFC 7807 error envelope with dereferenceable type URIs, cursor pagination, a token-bucket rate limit of 10 requests per second with a burst of 100, and an HMAC-SHA256-signed webhook surface carrying eight contact event types. It ships no official client SDK, no CLI and no MCP server.
finops:
- has_sources: true
  method: derived
  name: EmailOctopus Finops
  primary_unit: subscription
  service_category: ''
  slug: emailoctopus-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/emailoctopus.png
layout: provider
modified: '2026-08-13'
name: EmailOctopus
nav: Providers
network: true
overview: 'EmailOctopus publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Automation API, Campaign API, Contact API, and 3 more. Tagged areas include Email, Email Marketing, Newsletters, Campaigns, and Automation.


  The EmailOctopus catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  EmailOctopus'' developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, pricing, and 29 more developer resources.'
plans:
- name: EmailOctopus Plans Pricing
  plan_count: 3
  slug: emailoctopus-plans-pricing
- name: EmailOctopus Price Estimates
  plan_count: 0
  slug: emailoctopus-price-estimates
random_paper: 21
rate_limits:
- limit_count: 5
  name: EmailOctopus Rate Limits
  slug: emailoctopus-rate-limits
rules:
- authorship: generated
  effective_rule_count: 110
  extends:
  - spectral:oas
  name: EmailOctopus API Rules
  rule_count: 69
  severity_counts:
    error: 66
    hint: 0
    info: 1
    warn: 2
  slug: emailoctopus-rules
score:
  band: strong
  composite: 60.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 57.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.4
  coverage:
    artifact_dirs: 39
    catalog_earned: 68.5
    catalog_earned_first_party: 24.0
    catalog_gap: 46.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 18.2
    contract_quality: 61.2
    developer_ergonomics: 49.4
    discoverability: 66.1
    operational_transparency: 50.0
  previous_composite: 60.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: derived
    skills: derived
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
    score: 33.3
screenshot: https://apis.io/screenshots/emailoctopus/emailoctopus-2026-07-25T213222.png
security:
- kind: authentication
  name: EmailOctopus Authentication
  slug: emailoctopus-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: EmailOctopus Domain Security
  slug: emailoctopus-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: Pull EmailOctopus campaign performance
  slug: emailoctopus-campaign-reporting
  url: https://artifacts.apis.io/emailoctopus/skills/emailoctopus-campaign-reporting.md
- name: Subscribe a contact to an EmailOctopus list
  slug: emailoctopus-subscribe-contact
  url: https://artifacts.apis.io/emailoctopus/skills/emailoctopus-subscribe-contact.md
- name: Sync an audience into EmailOctopus in bulk
  slug: emailoctopus-sync-audience
  url: https://artifacts.apis.io/emailoctopus/skills/emailoctopus-sync-audience.md
- name: Consume EmailOctopus webhooks safely
  slug: emailoctopus-webhook-consumer
  url: https://artifacts.apis.io/emailoctopus/skills/emailoctopus-webhook-consumer.md
slug: emailoctopus
tags:
- Email
- Email Marketing
- Newsletters
- Campaigns
- Automation
- Contacts
- List
- Marketing
- Webhook
- Transactional Email
- Subscriber Management
- Reporting
website: https://emailoctopus.com
---
