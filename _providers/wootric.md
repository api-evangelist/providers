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
  score: 25.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 13
  human_in_the_loop: 0
  name: Wootric Agentic Access
  operation_count: 32
  slug: wootric-agentic-access
  summary_line: 32 operations · 13 acting
api_count: 1
apis:
- baseURL: https://api.wootric.com
  baseurl_source: declared
  description: Manage survey decline records
  name: Wootric Declines API
  phrasing_intents:
  - id: listDeclines
    intent: List survey declines across all users
    question: Which users declined our survey across the whole account?
  - id: listEndUserDeclines
    intent: List declines for one end user
    question: What declines has a specific end user recorded?
  - id: createDecline
    intent: Record a decline for an end user
    question: How do I log that a customer declined the survey?
  - id: getEndUserDecline
    intent: Get one decline for an end user
    question: What details are stored for a single decline?
  - id: deleteDecline
    intent: Delete a decline
    question: Can I remove a declined survey response?
  - id: updateDecline
    intent: Update a decline
    question: Can I change the end user recorded on a decline?
  phrasing_ops: 6
  slug: wootric-declines-api
- baseURL: https://api.wootric.com
  baseurl_source: declared
  description: Send email surveys and retrieve email statistics
  name: Wootric Email Surveys API
  phrasing_intents:
  - id: sendEmailSurvey
    intent: Email a survey to up to 100 recipients
    question: How do I email a survey to a batch of customers?
  - id: sendEmailSurveyCsv
    intent: Email surveys from a CSV
    question: Can I send surveys to up to 5000 recipients from a CSV?
  - id: getEmailStats
    intent: Get email survey statistics
    question: How many email surveys were sent over a period?
  - id: getEmailStatsSources
    intent: List email sources for stats
    question: Which sources feed my email statistics?
  - id: generateBounceReport
    intent: Email a bounce report to the account owner
    question: Can I get a report of emails that bounced?
  phrasing_ops: 5
  slug: wootric-email-surveys-api
- baseURL: https://api.wootric.com
  baseurl_source: declared
  description: Manage end user profiles and metadata
  name: Wootric End Users API
  phrasing_intents:
  - id: listEndUsers
    intent: List end users
    question: How do I get every end user in my account?
  - id: createEndUser
    intent: Create an end user
    question: How do I add a new end user to Wootric?
  - id: getEndUser
    intent: Get an end user
    question: How do I look up one end user by ID?
  - id: updateEndUser
    intent: Update an end user
    question: How do I change an end user's email or properties?
  - id: deleteEndUser
    intent: Delete an end user
    question: How do I remove an end user from my account?
  - id: getEndUserByPhone
    intent: Find an end user by phone number
    question: How do I find an end user from their phone number?
  - id: exportEndUserData
    intent: Export an end user's data
    question: How do I export all data for one end user?
  phrasing_ops: 7
  slug: wootric-end-users-api
- baseURL: https://api.wootric.com
  baseurl_source: declared
  description: Retrieve NPS summary metrics
  name: Wootric Metrics API
  phrasing_intents:
  - id: getNpsSummary
    intent: Get NPS summary metrics
    question: What is my NPS score for last month?
  phrasing_ops: 1
  slug: wootric-metrics-api
- baseURL: https://api.wootric.com
  baseurl_source: declared
  description: Manage NPS/CSAT/CES survey responses
  name: Wootric Responses API
  phrasing_intents:
  - id: listResponses
    intent: List all survey responses
    question: How do I pull every survey response from Wootric?
  - id: updateResponse
    intent: Update a survey response
    question: How do I mark a survey response as completed?
  - id: listEndUserResponses
    intent: List all responses for an end user
    question: What survey responses has a particular customer given?
  - id: createResponse
    intent: Submit a survey response for an end user
    question: How do I record a customer's NPS score?
  - id: getEndUserResponse
    intent: Get one survey response for an end user
    question: What score did a specific customer give on a survey?
  - id: deleteResponse
    intent: Delete a survey response
    question: How do I remove a customer's survey response?
  - id: listPromoterResponses
    intent: List promoter responses for an end user
    question: What 9-10 responses has a customer given?
  - id: listPassiveResponses
    intent: List passive responses for an end user
    question: What 7-8 responses has a customer given?
  phrasing_ops: 9
  slug: wootric-responses-api
- baseURL: https://api.wootric.com
  baseurl_source: declared
  description: Access segment definitions
  name: Wootric Segments API
  phrasing_intents:
  - id: listSegments
    intent: List survey segments
    question: What segments are set up for my surveys?
  phrasing_ops: 1
  slug: wootric-segments-api
- baseURL: https://api.wootric.com
  baseurl_source: declared
  description: Manage end user survey settings
  name: Wootric Settings API
  phrasing_intents:
  - id: getEndUserSettings
    intent: Get an end user's survey settings
    question: What survey settings are configured for a specific end user?
  - id: updateEndUserSettings
    intent: Update an end user's survey settings
    question: How do I stop a user from getting the web NPS survey?
  phrasing_ops: 2
  slug: wootric-settings-api
- baseURL: https://api.wootric.com
  baseurl_source: declared
  description: Access survey template configurations
  name: Wootric Survey Templates API
  phrasing_intents:
  - id: listSurveyTemplates
    intent: List survey templates
    question: What survey templates are available for my NPS, CSAT or CES programs?
  phrasing_ops: 1
  slug: wootric-survey-templates-api
artifact_total: 31
collections:
- collection_type: open
  name: Wootric Declines API
  slug: open-wootric-declines-api
- collection_type: open
  name: Wootric Declines Email Surveys API
  slug: open-wootric-email-surveys-api
- collection_type: open
  name: Wootric Declines End Users API
  slug: open-wootric-end-users-api
- collection_type: open
  name: Wootric Declines Metrics API
  slug: open-wootric-metrics-api
- collection_type: open
  name: Wootric Declines Responses API
  slug: open-wootric-responses-api
- collection_type: open
  name: Wootric Declines Segments API
  slug: open-wootric-segments-api
- collection_type: open
  name: Wootric Declines Settings API
  slug: open-wootric-settings-api
- collection_type: open
  name: Wootric Declines Survey Templates API
  slug: open-wootric-survey-templates-api
common:
- group: other
  href: https://artifacts.apis.io/wootric/capabilities/wootric-capability-edges.yml
  title: Wootric Business Capability Map
  type: CapabilityMap
  url: capabilities/wootric-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/wootric/agentic-access/wootric-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/wootric-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/wootric/security/wootric-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wootric-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/wootric/authentication/wootric-authentication.yml
  title: ''
  type: Authentication
  url: authentication/wootric-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://wootric.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.wootric.com/api/
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/Wootric
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/wootric
- group: company
  title: ''
  type: Blog
  url: https://www.wootric.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://wootric.com/pricing/
- group: operate
  title: ''
  type: StatusPage
  url: https://github.com/Wootric/status_pages
- group: other
  title: ''
  type: X
  url: https://twitter.com/wootric
- group: commercial
  href: https://artifacts.apis.io/wootric/plans/wootric-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/wootric-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/wootric/rate-limits/wootric-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/wootric-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/wootric/finops/wootric-finops.yml
  title: ''
  type: FinOps
  url: finops/wootric-finops.yml
created: '2026-06-13'
description: Wootric (now part of InMoment) is a customer experience platform with a REST API for managing NPS, CSAT, and CES surveys, accessing feedback responses, and managing customer experience programs. The API supports end user management, survey distribution via email and SMS, response retrieval with promoter/passive/detractor filtering, metric summaries, and multi-region deployments across US, EU, and AU environments.
examples:
- key_count: 4
  name: Create End User
  slug: create-end-user
- key_count: 4
  name: Create Survey Response
  slug: create-survey-response
- key_count: 4
  name: Get Nps Summary
  slug: get-nps-summary
- key_count: 4
  name: Send Email Survey
  slug: send-email-survey
finops:
- has_sources: false
  method: generated
  name: Wootric Finops
  primary_unit: ''
  service_category: ''
  slug: wootric-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/wootric.png
json_schemas:
- name: EndUser
  property_count: 9
  slug: end-user
- name: NpsSummary
  property_count: 7
  slug: nps-summary
- name: SurveyResponse
  property_count: 10
  slug: survey-response
jsonld:
- class_count: 14
  name: Wootric Context
  property_count: 24
  slug: wootric-context
layout: provider
modified: '2026-06-13'
name: Wootric
nav: Providers
network: true
overview: 'Wootric publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Declines API, Email Surveys API, End Users API, and 5 more. Tagged areas include Customer Experience, NPS, CSAT, CES, and Customer Effort Score.


  The Wootric catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Wootric''s developer surface includes authentication, documentation, engineering blog, pricing, and 11 more developer resources.'
plans:
- name: Wootric Plans Pricing
  plan_count: 3
  slug: wootric-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 1
  name: Wootric Rate Limits
  slug: wootric-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Wootric — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: wootric-jsonschema-spectral-rules
score:
  band: thin
  composite: 31.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 32.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.07
  coverage:
    artifact_dirs: 21
    catalog_earned: 56.3
    catalog_earned_first_party: 0.0
    catalog_gap: 58.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 9.8
    contract_quality: 62.1
    developer_ergonomics: 23.3
    discoverability: 66.1
    operational_transparency: 9.5
  previous_composite: 31.1
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/wootric/wootric-2026-06-20T201542.png
security:
- kind: authentication
  name: Wootric Authentication
  slug: wootric-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Wootric Domain Security
  slug: wootric-domain-security
  summary_line: TLSv1.3 · DNSSEC
slug: wootric
tags:
- Customer Experience
- NPS
- CSAT
- CES
- Customer Effort Score
- Surveys
- Feedback
- Voice of the Customer
website: https://wootric.com/
---
