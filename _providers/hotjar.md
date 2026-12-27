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
  score: 27.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Hotjar Agentic Access
  operation_count: 5
  slug: hotjar-agentic-access
  summary_line: 5 operations · 2 acting
api_count: 1
apis:
- description: The Hotjar Events API is a client-side JavaScript API that allows developers to send custom events to Hotjar when specific actions take place on a website. These events can be used to filter collected
  name: Hotjar Events API
  slug: events-api
- description: The Hotjar Identify API is a client-side JavaScript API that allows developers to pass user data to Hotjar, saving it as User Attributes. These attributes enable advanced filtering and segmentation of
  name: Hotjar Identify API
  slug: identify-api
- description: The Hotjar JavaScript SDK (@hotjar/browser) is an npm package that provides a programmatic interface for integrating Hotjar directly into JavaScript applications. It allows developers to initialize Ho
  name: Hotjar JavaScript SDK
  slug: javascript-sdk
- baseURL: https://api.hotjar.com
  baseurl_source: declared
  description: OAuth 2.0 client credentials authentication endpoints for obtaining access tokens.
  name: hotjar Authentication API
  phrasing_intents:
  - id: createOAuthToken
    intent: Get an access token for the Hotjar API
    question: How do I get an access token to call the Hotjar API?
  phrasing_ops: 1
  slug: hotjar-authentication-api
- baseURL: https://api.hotjar.com
  baseurl_source: declared
  description: Endpoints for exporting and listing survey response data with cursor-based pagination.
  name: hotjar Survey Responses API
  phrasing_intents:
  - id: listSurveyResponses
    intent: List survey responses
    question: How do I pull all the responses from a survey?
  phrasing_ops: 1
  slug: hotjar-survey-responses-api
- baseURL: https://api.hotjar.com
  baseurl_source: declared
  description: Endpoints for listing surveys and retrieving survey details for a specific site.
  name: hotjar Surveys API
  phrasing_intents:
  - id: listSurveys
    intent: List surveys on a site
    question: Which surveys are set up on my site?
  - id: getSurvey
    intent: Get a survey's details
    question: What questions and status does a specific survey have?
  phrasing_ops: 2
  slug: hotjar-surveys-api
- baseURL: https://api.hotjar.com
  baseurl_source: declared
  description: Endpoints for looking up user data and submitting deletion requests for GDPR compliance.
  name: hotjar User Lookup API
  phrasing_intents:
  - id: userLookup
    intent: Look up or delete a user's data
    question: How do I find all the data Hotjar holds about a specific user?
  phrasing_ops: 1
  slug: hotjar-user-lookup-api
artifact_total: 50
collections:
- collection_type: open
  name: Hotjar REST Authentication API
  slug: open-hotjar-authentication-api
- collection_type: open
  name: Hotjar REST API
  slug: open-hotjar-rest-api
- collection_type: open
  name: Hotjar REST Authentication Survey Responses API
  slug: open-hotjar-survey-responses-api
- collection_type: open
  name: Hotjar REST Authentication Surveys API
  slug: open-hotjar-surveys-api
- collection_type: open
  name: Hotjar REST Authentication User Lookup API
  slug: open-hotjar-user-lookup-api
common:
- group: commercial
  href: https://artifacts.apis.io/hotjar/plans/hotjar-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hotjar-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/hotjar/rate-limits/hotjar-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/hotjar-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/hotjar/finops/hotjar-finops.yml
  title: ''
  type: FinOps
  url: finops/hotjar-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://contentsquare.com/blog/
- group: other
  href: https://artifacts.apis.io/hotjar/capabilities/hotjar-capability-edges.yml
  title: Hotjar Business Capability Map
  type: CapabilityMap
  url: capabilities/hotjar-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://hotjar.com
- group: agent
  href: https://artifacts.apis.io/hotjar/agentic-access/hotjar-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/hotjar-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/hotjar/security/hotjar-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hotjar-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/hotjar/authentication/hotjar-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hotjar-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/hotjar
- group: design
  href: https://artifacts.apis.io/hotjar/json-ld/hotjar-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/hotjar-context.jsonld
- group: docs
  href: https://artifacts.apis.io/hotjar/json-schema/hotjar-survey-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/hotjar-survey-schema.json
- group: docs
  href: https://artifacts.apis.io/hotjar/json-schema/hotjar-survey-response-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/hotjar-survey-response-schema.json
- group: docs
  href: https://artifacts.apis.io/hotjar/json-schema/hotjar-user-lookup-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/hotjar-user-lookup-schema.json
description: Hotjar is a behavior analytics and user feedback platform that helps businesses understand how users interact with their website through heatmaps, session recordings, surveys, and feedback widgets.
features:
- 'Free: 5,000 monthly sessions on new Contentsquare platform'
- 'Growth: $49/month annual'
- Legacy Observe Plus $32/mo (100 daily sessions)
- Legacy Observe Business $80/mo (500 daily sessions)
- Legacy Observe Scale $171/mo
- 'Pro / Enterprise: custom pricing'
- Heatmaps (click, scroll, move)
- Session replay (anonymized)
- Surveys and feedback widgets
- Funnels and conversion tracking
- Engage product for moderated user interviews
- Insights API at insights.hotjar.com
- OAuth + API tokens
- Webhooks via Insights
- Privacy controls (PII masking, IP suppression)
- Migration to unified Contentsquare platform through 2026
finops:
- has_sources: true
  method: generated
  name: Hotjar Finops
  primary_unit: ''
  service_category: Digital Experience
  slug: hotjar-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/hotjar.png
json_schemas:
- name: Error
  property_count: 2
  slug: hotjar-error
- name: OAuthToken
  property_count: 3
  slug: hotjar-oauthtoken
- name: Hotjar Survey Response
  property_count: 4
  slug: hotjar-survey-response
- name: Hotjar Survey
  property_count: 9
  slug: hotjar-survey
- name: SurveyAnswer
  property_count: 2
  slug: hotjar-surveyanswer
- name: SurveyListResponse
  property_count: 2
  slug: hotjar-surveylistresponse
- name: SurveyQuestion
  property_count: 7
  slug: hotjar-surveyquestion
- name: SurveyResponse
  property_count: 4
  slug: hotjar-surveyresponse
- name: SurveyResponseListResponse
  property_count: 2
  slug: hotjar-surveyresponselistresponse
- name: SurveyResponseTag
  property_count: 1
  slug: hotjar-surveyresponsetag
- name: Hotjar User Lookup Request
  property_count: 3
  slug: hotjar-user-lookup
- name: UserLookupRequest
  property_count: 3
  slug: hotjar-userlookuprequest
- name: UserLookupResponse
  property_count: 2
  slug: hotjar-userlookupresponse
json_structures:
- name: Hotjar Structure
  property_count: 0
  slug: hotjar-structure
jsonld:
- class_count: 0
  name: Hotjar Context
  property_count: 7
  slug: hotjar-context
layout: provider
modified: '2026-10-06'
name: Hotjar
nav: Providers
network: true
overview: 'Hotjar publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Authentication API, Survey Responses API, Surveys API, and 4 more. Tagged areas include Analytics, Surveys, Tracking, Personalization, and Segmentation.


  The Hotjar catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Hotjar''s developer surface includes engineering blog, authentication, and 12 more developer resources.'
plans:
- name: Hotjar Plans Pricing
  plan_count: 6
  slug: hotjar-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 2
  name: Hotjar Rate Limits
  slug: hotjar-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Hotjar — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: hotjar-jsonschema-spectral-rules
score:
  band: thin
  composite: 27.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.08
      facet: regulatory
      mean: 15.1
      score: 14.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 28.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.69
  coverage:
    artifact_dirs: 21
    catalog_earned: 42.3
    catalog_earned_first_party: 0.0
    catalog_gap: 72.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 9.8
    contract_quality: 62.2
    developer_ergonomics: 23.3
    discoverability: 51.8
    operational_transparency: 4.8
  previous_composite: 27.7
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/hotjar/hotjar-2026-06-20T182845.png
security:
- kind: authentication
  name: Hotjar Authentication
  slug: hotjar-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Hotjar Domain Security
  slug: hotjar-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: hotjar
tags:
- Analytics
- Surveys
- Tracking
- Personalization
- Segmentation
website: https://hotjar.com
---
