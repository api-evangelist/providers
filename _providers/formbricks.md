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
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 23.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 14
  human_in_the_loop: 0
  name: Formbricks Agentic Access
  operation_count: 26
  slug: formbricks-agentic-access
  summary_line: 26 operations · 14 acting
api_count: 1
apis:
- baseURL: https://app.formbricks.com/api
  baseurl_source: declared
  description: Define code and no-code actions that trigger in-product surveys.
  name: Formbricks Action Classes API
  phrasing_intents:
  - id: getActionClasses
    intent: List action classes
    question: What action classes are configured for my account?
  - id: createActionClass
    intent: Create an action class
    question: How do I create a new action class for my surveys?
  - id: deleteActionClass
    intent: Delete an action class
    question: Can I delete an action class I no longer use?
  phrasing_ops: 3
  slug: formbricks-action-classes-api
- baseURL: https://app.formbricks.com/api
  baseurl_source: declared
  description: Public unauthenticated Client API used by survey front-ends.
  name: Formbricks Client API
  phrasing_intents:
  - id: createDisplay
    intent: Record a survey display for a contact
    question: How do I mark a survey as displayed for a contact?
  - id: createClientResponse
    intent: Submit a survey response from the front-end
    question: How does a survey front-end submit a completed response?
  phrasing_ops: 2
  slug: formbricks-client-api
- baseURL: https://app.formbricks.com/api
  baseurl_source: declared
  description: Manage contacts and contact attribute keys.
  name: Formbricks Contacts API
  phrasing_intents:
  - id: getContacts
    intent: List contacts
    question: How do I list all contacts in my Formbricks account?
  - id: bulkUpsertContacts
    intent: Create or update many contacts at once
    question: Can I upsert several hundred contacts and their attributes in one call?
  - id: getContact
    intent: Get a contact
    question: How do I look up one contact by ID?
  - id: getContactAttributeKeys
    intent: List contact attribute keys
    question: What contact attribute keys have I defined?
  - id: createContactAttributeKey
    intent: Create a contact attribute key
    question: How do I add a new custom field to contacts?
  phrasing_ops: 5
  slug: formbricks-contacts-api
- baseURL: https://app.formbricks.com/api
  baseurl_source: declared
  description: Account and environment information for an API key.
  name: Formbricks Me API
  phrasing_intents:
  - id: getMe
    intent: Get my account information
    question: Which environment and project does my API key belong to?
  phrasing_ops: 1
  slug: formbricks-me-api
- baseURL: https://app.formbricks.com/api
  baseurl_source: declared
  description: Create, query, and manage survey responses.
  name: Formbricks Responses API
  phrasing_intents:
  - id: getResponses
    intent: List survey responses
    question: Which responses have been submitted to a survey?
  - id: createResponse
    intent: Submit a survey response
    question: How do I record a completed survey submission?
  - id: getResponse
    intent: Get a survey response
    question: What answers were given in a specific response?
  - id: updateResponse
    intent: Update a survey response
    question: Can I change the answers in a response after it's submitted?
  - id: deleteResponse
    intent: Delete a survey response
    question: Can I remove a submitted survey response?
  phrasing_ops: 5
  slug: formbricks-responses-api
- baseURL: https://app.formbricks.com/api
  baseurl_source: declared
  description: Create and manage surveys.
  name: Formbricks Surveys API
  phrasing_intents:
  - id: getSurveys
    intent: List surveys in an environment
    question: What surveys exist in my environment?
  - id: createSurvey
    intent: Create a survey
    question: How do I create a new survey?
  - id: getSurvey
    intent: Get a survey
    question: How do I view one survey's details?
  - id: updateSurvey
    intent: Update a survey
    question: How do I change a survey's questions or status?
  - id: deleteSurvey
    intent: Delete a survey
    question: How do I delete a survey?
  - id: getSurveyContactLinks
    intent: Generate single-use links for a segment
    question: How do I get a personalized survey link for each contact in a segment?
  phrasing_ops: 6
  slug: formbricks-surveys-api
- baseURL: https://app.formbricks.com/api
  baseurl_source: declared
  description: Real-time HTTP notifications for response events.
  name: Formbricks Webhooks API
  phrasing_intents:
  - id: getWebhooks
    intent: List webhooks
    question: Which webhooks are configured for my Formbricks account?
  - id: createWebhook
    intent: Create a webhook
    question: How do I send survey responses to my own server when a form is submitted?
  - id: getWebhook
    intent: Get a webhook
    question: What triggers and URL does a particular webhook have?
  - id: deleteWebhook
    intent: Delete a webhook
    question: How do I stop Formbricks from sending responses to a webhook URL?
  phrasing_ops: 4
  slug: formbricks-webhooks-api
artifact_total: 22
collections:
- collection_type: open
  name: Formbricks Action Classes API
  slug: open-formbricks-action-classes-api
- collection_type: open
  name: Formbricks Action Classes Client API
  slug: open-formbricks-client-api
- collection_type: open
  name: Formbricks Action Classes Contacts API
  slug: open-formbricks-contacts-api
- collection_type: open
  name: Formbricks Action Classes Me API
  slug: open-formbricks-me-api
- collection_type: open
  name: Formbricks Action Classes Responses API
  slug: open-formbricks-responses-api
- collection_type: open
  name: Formbricks Action Classes Surveys API
  slug: open-formbricks-surveys-api
- collection_type: open
  name: Formbricks Action Classes Webhooks API
  slug: open-formbricks-webhooks-api
- collection_type: open
  name: Formbricks API
  slug: open-formbricks
common:
- group: other
  href: https://artifacts.apis.io/formbricks/capabilities/formbricks-capability-edges.yml
  title: Formbricks Business Capability Map
  type: CapabilityMap
  url: capabilities/formbricks-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/formbricks/agentic-access/formbricks-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/formbricks-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/formbricks/security/formbricks-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/formbricks-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/formbricks/authentication/formbricks-authentication.yml
  title: ''
  type: Authentication
  url: authentication/formbricks-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/formbricks
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/formbricks
- group: company
  title: ''
  type: Website
  url: https://www.formbricks.com
- group: docs
  title: ''
  type: Documentation
  url: https://formbricks.com/docs
- group: commercial
  href: https://artifacts.apis.io/formbricks/plans/formbricks-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/formbricks-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/formbricks/rate-limits/formbricks-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/formbricks-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/formbricks/finops/formbricks-finops.yml
  title: ''
  type: FinOps
  url: finops/formbricks-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://formbricks.com/blog
- group: design
  title: ''
  type: SpectralRules
  url: https://github.com/formbricks/hub/blob/200c1ac9a0d67e7f5333cd8ad702d6dde1ed5305/.spectral.yaml
created: '2026-06-20'
description: Formbricks is an open-source experience management and survey platform (a privacy-first Typeform / Qualtrics alternative). Its REST API lets you create and manage surveys, collect and query responses, manage contacts and their attributes, and wire up webhooks, with a Public Client API (no auth) for survey delivery and a Management API authenticated with an x-api-key header.
finops:
- has_sources: true
  method: generated
  name: Formbricks Finops
  primary_unit: ''
  service_category: Analytics and Experience Management
  slug: formbricks-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/formbricks.png
layout: provider
modified: '2026-06-20'
name: Formbricks
nav: Providers
network: true
overview: 'Formbricks publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Action Classes API, Client API, Contacts API, and 4 more. Tagged areas include Surveys, Experience Management, Feedback, Forms, and Open Source.


  The Formbricks catalog on APIs.io includes 1 Spectral governance ruleset.


  Formbricks'' developer surface includes authentication, documentation, engineering blog, and 10 more developer resources.'
plans:
- name: Formbricks Plans Pricing
  plan_count: 5
  slug: formbricks-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 5
  name: Formbricks Rate Limits
  slug: formbricks-rate-limits
rules:
- authorship: provider
  effective_rule_count: 41
  extends:
  - spectral:oas
  name: Formbricks — hub rules
  rule_count: 0
  severity_counts:
    error: 0
    hint: 0
    info: 0
    warn: 0
  slug: formbricks-hub-spectral-rules
score:
  band: thin
  composite: 32.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 31.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.93
  coverage:
    artifact_dirs: 17
    catalog_earned: 48.0
    catalog_earned_first_party: 5.0
    catalog_gap: 67.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 15.2
    contract_quality: 54.1
    developer_ergonomics: 31.4
    discoverability: 66.1
    operational_transparency: 11.9
  previous_composite: 32.9
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/formbricks/formbricks-2026-06-20T181436.png
security:
- kind: authentication
  name: Formbricks Authentication
  slug: formbricks-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Formbricks Domain Security
  slug: formbricks-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: formbricks
tags:
- Surveys
- Experience Management
- Feedback
- Forms
- Open Source
website: https://www.formbricks.com
---
