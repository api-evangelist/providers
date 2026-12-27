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
    error_semantics: false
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
  score: 21.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Wufoo Agentic Access
  operation_count: 18
  slug: wufoo-agentic-access
  summary_line: 18 operations · 4 acting
api_count: 1
apis:
- baseURL: https://{subscriber}/
  baseurl_source: declared
  description: Wufoo webhooks POST form-submission payloads to a subscriber URL at the moment an entry is created. Up to 10 webhooks per form, with optional handshake key for verification and optional metadata for r
  name: Wufoo Webhooks
  slug: wufoo-webhooks
- baseURL: https://{subdomain}.wufoo.com/api/v3
  baseurl_source: declared
  description: Read comments attached to entries.
  name: Wufoo Comments API
  phrasing_intents:
  - id: listFormComments
    intent: List comments on entries
    question: How do I see the comments people left on entries for a form?
  - id: countFormComments
    intent: Count comments on a form
    question: How many comments have been left on a form?
  phrasing_ops: 2
  slug: wufoo-comments-api
- baseURL: https://{subdomain}.wufoo.com/api/v3
  baseurl_source: declared
  description: Read and create form submissions.
  name: Wufoo Entries API
  phrasing_intents:
  - id: listFormEntries
    intent: List submissions to a form
    question: What entries have been sent to a particular Wufoo form?
  - id: submitFormEntry
    intent: Submit a new entry to a form
    question: How do I submit a new submission to a form?
  - id: countFormEntries
    intent: Count a form's submissions
    question: How many entries has a form received?
  - id: listReportEntries
    intent: List entries matching report criteria
    question: How do I see the entries that match a saved report?
  - id: countReportEntries
    intent: Count entries in a report
    question: How many entries are in a saved report?
  phrasing_ops: 5
  slug: wufoo-entries-api
- baseURL: https://{subdomain}.wufoo.com/api/v3
  baseurl_source: declared
  description: Read the field structure of a form or report.
  name: Wufoo Fields API
  phrasing_intents:
  - id: listFormFields
    intent: Get the fields of a form
    question: What fields does a particular Wufoo form have?
  - id: listReportFields
    intent: Get the fields of a report
    question: Which fields does a report use to build its summary?
  phrasing_ops: 2
  slug: wufoo-fields-api
- baseURL: https://{subdomain}.wufoo.com/api/v3
  baseurl_source: declared
  description: Read forms and their metadata.
  name: Wufoo Forms API
  phrasing_intents:
  - id: listForms
    intent: List all forms
    question: Which online forms do I have in Wufoo?
  - id: getForm
    intent: Get a form by hash or title
    question: How do I look up one form by its title?
  phrasing_ops: 2
  slug: wufoo-forms-api
- baseURL: https://{subdomain}.wufoo.com/api/v3
  baseurl_source: declared
  description: Exchange credentials for an API key.
  name: Wufoo Login API
  phrasing_intents:
  - id: login
    intent: Exchange user credentials for a Wufoo API key
    question: Can I get a user's Wufoo API key from their email and password?
  phrasing_ops: 1
  slug: wufoo-login-api
- baseURL: https://{subdomain}.wufoo.com/api/v3
  baseurl_source: declared
  description: Read reports built on top of forms.
  name: Wufoo Reports API
  phrasing_intents:
  - id: listReports
    intent: List all reports in the account
    question: Which reports are available in my Wufoo account?
  - id: getReport
    intent: Get one report by hash or title
    question: How do I fetch a single report by its hash?
  - id: listReportEntries
    intent: List entries matching a report's criteria
    question: How do I pull the entries that a report matches?
  - id: countReportEntries
    intent: Count entries matching a report
    question: How many entries does a report match?
  - id: listReportFields
    intent: List the field structure of a report
    question: What fields make up a report's structure?
  phrasing_ops: 5
  slug: wufoo-reports-api
- baseURL: https://{subdomain}.wufoo.com/api/v3
  baseurl_source: declared
  description: Read account user information.
  name: Wufoo Users API
  phrasing_intents:
  - id: listUsers
    intent: List users in a Wufoo account
    question: Which users have access to my Wufoo account?
  phrasing_ops: 1
  slug: wufoo-users-api
- baseURL: https://{subdomain}.wufoo.com/api/v3
  baseurl_source: declared
  description: Subscribe to and unsubscribe from form submission webhooks.
  name: Wufoo Webhooks API
  phrasing_intents:
  - id: putFormWebhook
    intent: Subscribe a URL to form submissions
    question: How do I send every form submission to a webhook URL?
  - id: deleteFormWebhook
    intent: Unsubscribe a form webhook
    question: How do I stop a webhook from receiving form submissions?
  phrasing_ops: 2
  slug: wufoo-webhooks-api
- baseURL: https://{subdomain}.wufoo.com/api/v3
  baseurl_source: declared
  description: Read widgets inside reports.
  name: Wufoo Widgets API
  phrasing_intents:
  - id: listReportWidgets
    intent: List the widgets on a report
    question: What widgets make up a report in Wufoo?
  phrasing_ops: 1
  slug: wufoo-widgets-api
arazzos:
- description: Confirm a form exists, then subscribe a URL to its submission webhook.
  name: Wufoo Add a Form Webhook
  slug: wufoo-add-form-webhook-workflow
- description: Resolve a form, check its entry count, then page through its entries.
  name: Wufoo Browse Form Entries
  slug: wufoo-browse-form-entries-workflow
- description: Resolve a form, count its comments, then list them when any exist.
  name: Wufoo Moderate Form Comments
  slug: wufoo-moderate-form-comments-workflow
- description: Exchange a user's credentials for their API key, then list that user's forms.
  name: Wufoo Provision Builder User Forms
  slug: wufoo-provision-builder-user-forms-workflow
- description: Resolve a report, read its field structure, then pull its filtered entries.
  name: Wufoo Export Report Entries
  slug: wufoo-report-entries-export-workflow
- description: List reports, count a report's entries, then fetch them when non-empty.
  name: Wufoo Report Entry Stats
  slug: wufoo-report-entry-stats-workflow
- description: Resolve a report, list its widgets, then read its underlying field structure.
  name: Wufoo Report Widget Overview
  slug: wufoo-report-widget-overview-workflow
- description: Add a fresh webhook subscription, then delete the prior one by hash.
  name: Wufoo Rotate a Form Webhook
  slug: wufoo-rotate-form-webhook-workflow
- description: Discover a form, read its field structure, then submit a new entry.
  name: Wufoo Submit a Form Entry
  slug: wufoo-submit-form-entry-workflow
artifact_total: 64
asyncapis:
- description: Wufoo webhooks POST a form-submission payload to a subscriber URL the moment an entry is created. Each form supports up to 10 active webhooks. When the subscription is created with `metadata=true`, th
  name: Wufoo Webhooks
  slug: wufoo-webhooks-asyncapi
collections:
- collection_type: postman
  name: Wufoo REST Comments API
  slug: postman-wufoo-comments-api
- collection_type: postman
  name: Wufoo REST Comments Entries API
  slug: postman-wufoo-entries-api
- collection_type: postman
  name: Wufoo REST Comments Fields API
  slug: postman-wufoo-fields-api
- collection_type: postman
  name: Wufoo REST Comments Forms API
  slug: postman-wufoo-forms-api
- collection_type: postman
  name: Wufoo REST Comments Login API
  slug: postman-wufoo-login-api
- collection_type: postman
  name: Wufoo REST Comments Reports API
  slug: postman-wufoo-reports-api
- collection_type: postman
  name: Wufoo REST Comments Users API
  slug: postman-wufoo-users-api
- collection_type: postman
  name: Wufoo REST Comments Webhooks API
  slug: postman-wufoo-webhooks-api
- collection_type: postman
  name: Wufoo REST Comments Widgets API
  slug: postman-wufoo-widgets-api
- collection_type: open
  name: Wufoo REST Comments API
  slug: open-wufoo-comments-api
- collection_type: open
  name: Wufoo REST Comments Entries API
  slug: open-wufoo-entries-api
- collection_type: open
  name: Wufoo REST Comments Fields API
  slug: open-wufoo-fields-api
- collection_type: open
  name: Wufoo REST Comments Forms API
  slug: open-wufoo-forms-api
- collection_type: open
  name: Wufoo REST Comments Login API
  slug: open-wufoo-login-api
- collection_type: open
  name: Wufoo REST Comments Reports API
  slug: open-wufoo-reports-api
- collection_type: open
  name: Wufoo REST API
  slug: open-wufoo-rest-v3
- collection_type: open
  name: Wufoo REST Comments Users API
  slug: open-wufoo-users-api
- collection_type: open
  name: Wufoo REST Comments Webhooks API
  slug: open-wufoo-webhooks-api
- collection_type: open
  name: Wufoo REST Comments Widgets API
  slug: open-wufoo-widgets-api
common:
- group: company
  title: ''
  type: Website
  url: https://www.wufoo.com/
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/wufoo/overview
- group: agent
  href: https://artifacts.apis.io/wufoo/agentic-access/wufoo-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/wufoo-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/wufoo/security/wufoo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wufoo-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/wufoo/authentication/wufoo-authentication.yml
  title: ''
  type: Authentication
  url: authentication/wufoo-authentication.yml
- group: design
  href: https://artifacts.apis.io/wufoo/arazzo/wufoo-add-form-webhook-workflow.yml
  title: Wufoo Add a Form Webhook
  type: Arazzo
  url: arazzo/wufoo-add-form-webhook-workflow.yml
- group: design
  href: https://artifacts.apis.io/wufoo/arazzo/wufoo-browse-form-entries-workflow.yml
  title: Wufoo Browse Form Entries
  type: Arazzo
  url: arazzo/wufoo-browse-form-entries-workflow.yml
- group: design
  href: https://artifacts.apis.io/wufoo/arazzo/wufoo-moderate-form-comments-workflow.yml
  title: Wufoo Moderate Form Comments
  type: Arazzo
  url: arazzo/wufoo-moderate-form-comments-workflow.yml
- group: design
  href: https://artifacts.apis.io/wufoo/arazzo/wufoo-provision-builder-user-forms-workflow.yml
  title: Wufoo Provision Builder User Forms
  type: Arazzo
  url: arazzo/wufoo-provision-builder-user-forms-workflow.yml
- group: design
  href: https://artifacts.apis.io/wufoo/arazzo/wufoo-report-entries-export-workflow.yml
  title: Wufoo Export Report Entries
  type: Arazzo
  url: arazzo/wufoo-report-entries-export-workflow.yml
- group: design
  href: https://artifacts.apis.io/wufoo/arazzo/wufoo-report-entry-stats-workflow.yml
  title: Wufoo Report Entry Stats
  type: Arazzo
  url: arazzo/wufoo-report-entry-stats-workflow.yml
- group: design
  href: https://artifacts.apis.io/wufoo/arazzo/wufoo-report-widget-overview-workflow.yml
  title: Wufoo Report Widget Overview
  type: Arazzo
  url: arazzo/wufoo-report-widget-overview-workflow.yml
- group: design
  href: https://artifacts.apis.io/wufoo/arazzo/wufoo-rotate-form-webhook-workflow.yml
  title: Wufoo Rotate a Form Webhook
  type: Arazzo
  url: arazzo/wufoo-rotate-form-webhook-workflow.yml
- group: design
  href: https://artifacts.apis.io/wufoo/arazzo/wufoo-submit-form-entry-workflow.yml
  title: Wufoo Submit a Form Entry
  type: Arazzo
  url: arazzo/wufoo-submit-form-entry-workflow.yml
- group: start
  title: ''
  type: Portal
  url: https://www.wufoo.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://wufoo.github.io/docs/
- group: docs
  title: ''
  type: Documentation
  url: https://wufoo.github.io/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://wufoo.github.io/docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://help.surveymonkey.com/en/wufoo/integrations/wufoo-api/
- group: start
  title: ''
  type: Signup
  url: https://www.wufoo.com/signup/
- group: start
  title: ''
  type: Login
  url: https://www.wufoo.com/login/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.wufoo.com/pricing/
- group: commercial
  href: https://artifacts.apis.io/wufoo/plans/wufoo-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/wufoo-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/wufoo/rate-limits/wufoo-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/wufoo-rate-limits.yml
- group: other
  title: ''
  type: Features
  url: https://www.wufoo.com/features/
- group: build
  title: ''
  type: Integrations
  url: https://www.wufoo.com/partners/
- group: company
  title: ''
  type: Blog
  url: https://www.wufoo.com/blog/
- group: other
  title: ''
  type: RSS
  url: https://www.wufoo.com/blog/feed/
- group: operate
  title: ''
  type: Support
  url: https://help.surveymonkey.com/wufoo/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.wufoo.com/
- group: operate
  title: ''
  type: StatusRSS
  url: https://status.wufoo.com/history.rss
- group: operate
  title: ''
  type: StatusAtom
  url: https://status.wufoo.com/history.atom
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.wufoo.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.wufoo.com/privacy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/wufoo
- group: design
  href: https://artifacts.apis.io/wufoo/vocabulary/wufoo-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/wufoo-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/wufoo/json-ld/wufoo-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/wufoo-context.jsonld
- group: commercial
  href: https://artifacts.apis.io/wufoo/finops/wufoo-finops.yml
  title: ''
  type: FinOps
  url: finops/wufoo-finops.yml
- group: build
  title: Wufoo PHP API Wrapper
  type: SDKs
  url: https://github.com/wufoo/Wufoo-PHP-API-Wrapper
- group: build
  title: Wufoo Python SDK (pyfoo)
  type: SDKs
  url: https://github.com/wufoo/pyfoo
- group: build
  title: Wufoo Ruby Wrapper (wuparty)
  type: SDKs
  url: https://github.com/wufoo/wuparty
- group: build
  title: Wufoo Java SDK (j-woo)
  type: SDKs
  url: https://github.com/wufoo/j-woo
- group: build
  title: Wufoo jQuery API Wrapper
  type: SDKs
  url: https://github.com/wufoo/Wufoo-jQuery-API-Wrapper
- group: other
  href: https://artifacts.apis.io/wufoo/privacy/wufoo-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/wufoo-privacy-policy.yml
created: '2026-05-23'
description: Wufoo is an online form-builder owned by SurveyMonkey Inc. It lets non-developers build registration forms, surveys, contact forms, application forms, and payment forms through a drag-and-drop interface, then collect and report on submissions. Wufoo exposes a v3 REST API (Basic Auth, JSON/XML) over Forms, Entries, Fields, Users, Reports, Widgets, Comments, and Webhooks, plus push webhooks that POST form data to subscriber URLs at submission time.
examples:
- key_count: 2
  name: Wufoo Rest V3 List Entries Example
  slug: wufoo-rest-v3-list-entries-example
- key_count: 2
  name: Wufoo Rest V3 List Form Fields Example
  slug: wufoo-rest-v3-list-form-fields-example
- key_count: 2
  name: Wufoo Rest V3 List Forms Example
  slug: wufoo-rest-v3-list-forms-example
- key_count: 2
  name: Wufoo Rest V3 Put Webhook Example
  slug: wufoo-rest-v3-put-webhook-example
- key_count: 2
  name: Wufoo Rest V3 Submit Entry Example
  slug: wufoo-rest-v3-submit-entry-example
- key_count: 4
  name: Wufoo Webhooks Form Submission Example
  slug: wufoo-webhooks-form-submission-example
finops:
- has_sources: true
  method: derived
  name: Wufoo Finops
  primary_unit: account
  service_category: ''
  slug: wufoo-finops
  template: false
image: https://www.wufoo.com/images/wufoo-logo.png
json_schemas:
- name: Wufoo Entry
  property_count: 11
  slug: wufoo-entry
- name: Wufoo Field
  property_count: 11
  slug: wufoo-field
- name: Wufoo Form
  property_count: 16
  slug: wufoo-form
- name: Wufoo Report
  property_count: 11
  slug: wufoo-report
- name: Wufoo User
  property_count: 12
  slug: wufoo-user
- name: Wufoo Webhook Payload
  property_count: 8
  slug: wufoo-webhook-payload
json_structures:
- name: Wufoo Entry Structure
  property_count: 0
  slug: wufoo-entry-structure
- name: Wufoo Form Structure
  property_count: 0
  slug: wufoo-form-structure
jsonld:
- class_count: 43
  name: Wufoo Context
  property_count: 0
  slug: wufoo-context
layout: provider
modified: '2026-05-23'
name: Wufoo
nav: Providers
network: true
overview: 'Wufoo publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Webhooks, Comments API, Entries API, and 7 more. Tagged areas include Forms, Form Builder, Surveys, Data Collection, and Webhook.


  The Wufoo catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 3 Spectral governance rulesets.


  Wufoo''s developer surface includes authentication, developer portal, documentation, API reference, getting-started guide, signup flow, pricing, and 37 more developer resources.'
plans:
- name: Wufoo Plans Pricing
  plan_count: 5
  slug: wufoo-plans-pricing
- name: Wufoo Price Estimates
  plan_count: 0
  slug: wufoo-price-estimates
random_paper: 0
rate_limits:
- limit_count: 0
  name: Wufoo Rate Limits
  slug: wufoo-rate-limits
rules:
- authorship: generated
  effective_rule_count: 30
  extends:
  - spectral:asyncapi
  name: Wufoo — asyncapi rules
  rule_count: 3
  severity_counts:
    error: 1
    hint: 0
    info: 1
    warn: 1
  slug: wufoo-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Wufoo — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: wufoo-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 48
  extends:
  - spectral:oas
  name: Wufoo — rest v3 rules
  rule_count: 7
  severity_counts:
    error: 4
    hint: 0
    info: 1
    warn: 2
  slug: wufoo-rest-v3-rules
score:
  band: strong
  composite: 55.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.55
      facet: regulatory
      mean: 19.5
      score: 15.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.34
  coverage:
    artifact_dirs: 29
    catalog_earned: 78.0
    catalog_earned_first_party: 12.0
    catalog_gap: 37.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 27.3
    contract_quality: 67.3
    developer_ergonomics: 73.3
    discoverability: 66.1
    operational_transparency: 19.0
  previous_composite: 55.3
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 15.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/wufoo/wufoo-2026-06-20T201637.png
security:
- kind: authentication
  name: Wufoo Authentication
  slug: wufoo-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Wufoo Domain Security
  slug: wufoo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: wufoo
tags:
- Forms
- Form Builder
- Surveys
- Data Collection
- Webhook
- Payments
- SurveyMonkey
website: https://www.wufoo.com/
---
