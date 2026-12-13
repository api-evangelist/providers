---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    pagination_ratio: false
    protected_resource_metadata: false
    rate_limit_signal: documented
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.7
  scored_at: '2026-12-12'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Apptentive Agentic Access
  operation_count: 36
  slug: apptentive-agentic-access
  summary_line: 36 operations · 1 acting
api_count: 1
apis:
- baseURL: https://data.apptentive.com
  baseurl_source: declared
  description: experimental data endpoints
  name: Apptentive Experimental API
  phrasing_intents:
  - id: getBasicSingleSurveyResponses
    intent: List survey responses
    question: How do I pull all survey responses from an app?
  - id: getBasicSingleSurveyResponse
    intent: Get one survey response
    question: How do I fetch a single survey response by its ID?
  - id: getBasicNotes
    intent: List notes
    question: How do I list notes on an app?
  - id: getBasicSingleNote
    intent: Get one note
    question: How do I fetch a single note by its ID?
  - id: getSDKDistribution
    intent: Get native SDK version distribution
    question: What native SDK versions are my users on?
  - id: getRatingDialog
    intent: List rating dialog requests
    question: How do I see the request-to-rate dialogs my users were shown?
  phrasing_ops: 6
  slug: apptentive-experimental-api
- baseURL: https://data.apptentive.com
  baseurl_source: declared
  description: info endpoints
  name: Apptentive Info API
  phrasing_intents:
  - id: showDataEndpoints
    intent: List the data endpoints available to me
    question: Which data endpoints can I access with my API key?
  phrasing_ops: 1
  slug: apptentive-info-api
- baseURL: https://data.apptentive.com
  baseurl_source: declared
  description: metrics data endpoints
  name: Apptentive Metrics API
  phrasing_intents:
  - id: getAllApps
    intent: List apps available to the API key
    question: Which apps can my API key see in the metrics service?
  - id: getActiveUsersData
    intent: Get active users for an app
    question: How many active users did my app have each day last month?
  - id: getNotes
    intent: Get notes submitted for an app
    question: How many notes have users submitted in my app?
  - id: getSurveys
    intent: Get survey responses for an app
    question: How many surveys have users completed in my app?
  - id: getLovePercentData
    intent: Get the love percent for an app
    question: What is my app's love percent?
  - id: getRatings
    intent: Get star ratings for an app
    question: What star ratings has my app received?
  - id: getRetention
    intent: Get app retention data
    question: What is my app's retention rate?
  - id: getFSCounts
    intent: Get fan signals counts for an app
    question: How many fan signals has my app received?
  phrasing_ops: 19
  slug: apptentive-metrics-api
- baseURL: https://data.apptentive.com
  baseurl_source: declared
  description: raw data endpoints
  name: Apptentive Raw API
  phrasing_intents:
  - id: getMessages
    intent: List messages in an app
    question: How do I pull all the messages sent to my app?
  - id: getDevices
    intent: List devices in an app
    question: Which devices have connected to my app?
  - id: getSingleDevice
    intent: Get one device in an app
    question: How do I look up a single device by its id?
  - id: getPeople
    intent: List people in an app
    question: Who are the people using my app?
  - id: getSinglePerson
    intent: Get one person in an app
    question: How do I look up a single person by their id?
  - id: getConversations
    intent: List conversations in an app
    question: How do I pull all conversations in my app?
  - id: getSingleConversation
    intent: Get one conversation in an app
    question: How do I look up a single conversation by its id?
  - id: getRawV2AppsByAppIdConversationAllDataByConversationId
    intent: Get full data for a conversation
    question: How do I get every piece of data stored for a conversation?
  phrasing_ops: 10
  slug: apptentive-raw-api
artifact_total: 17
collections:
- collection_type: open
  name: public-api-service experimental API
  slug: open-apptentive-experimental-api
- collection_type: open
  name: public-api-service experimental info API
  slug: open-apptentive-info-api
- collection_type: open
  name: public-api-service experimental metrics API
  slug: open-apptentive-metrics-api
- collection_type: open
  name: public-api-service experimental raw API
  slug: open-apptentive-raw-api
common:
- group: other
  href: https://artifacts.apis.io/apptentive/capabilities/apptentive-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/apptentive-capability-edges.yml
- group: operate
  href: https://artifacts.apis.io/apptentive/rate-limits/apptentive-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/apptentive-rate-limits.yml
- group: other
  href: https://artifacts.apis.io/apptentive/overlays/apptentive-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/apptentive-openapi-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/apptentive/security/apptentive-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/apptentive-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/apptentive/agentic-access/apptentive-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/apptentive-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/apptentive/authentication/apptentive-authentication.yml
  title: ''
  type: Authentication
  url: authentication/apptentive-authentication.yml
- group: build
  href: https://artifacts.apis.io/apptentive/packages/apptentive-packages.yml
  title: ''
  type: Packages
  url: packages/apptentive-packages.yml
- group: build
  href: https://artifacts.apis.io/apptentive/packages/apptentive-packages.yml
  title: ''
  type: SDKs
  url: packages/apptentive-packages.yml
- group: agent
  href: https://artifacts.apis.io/apptentive/mcp/apptentive-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/apptentive-mcp.yml
- group: agent
  href: https://artifacts.apis.io/apptentive/llms/apptentive-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/apptentive-llms.txt
- group: design
  href: https://artifacts.apis.io/apptentive/conventions/apptentive-conventions.yml
  title: ''
  type: Conventions
  url: conventions/apptentive-conventions.yml
- group: design
  href: https://artifacts.apis.io/apptentive/conformance/apptentive-conformance.yml
  title: ''
  type: Conformance
  url: conformance/apptentive-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.alchemer.com/security/
- group: auth
  href: https://artifacts.apis.io/apptentive/security/apptentive-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/apptentive-trust-center.yml
- group: design
  href: https://artifacts.apis.io/apptentive/lifecycle/apptentive-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/apptentive-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.apptentive.com
- group: agent
  href: https://artifacts.apis.io/apptentive/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: docs
  title: ''
  type: Documentation
  url: https://help.alchemer.com/help/alchemer-digital-api
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/apptentive
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.alchemer.com/apptentive-master-service-agreement/
- group: operate
  title: ''
  type: Support
  url: https://help.alchemer.com/
- group: company
  title: ''
  type: Blog
  url: https://www.alchemer.com/resources/blog/
- group: company
  title: ''
  type: Website
  url: http://apptentive.com
- group: commercial
  href: https://artifacts.apis.io/apptentive/terms/apptentive-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/apptentive-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/apptentive/eligibility/apptentive-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/apptentive-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/apptentive/data-license/apptentive-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/apptentive-data-license.yml
created: '2026-07-17'
description: Apptentive, now Alchemer Mobile / Alchemer Digital, is a mobile customer engagement and in-app feedback platform used to run surveys, message prompts (Notes), ratings/review prompts, and Fan Signals inside iOS, Android, React Native, and web apps. Its public Data API at data.apptentive.com gives customers read-only export and analytics access to app metrics (active users, retention, Love Percent, Net Fan Score, ratings, reviews), survey and note reporting, and raw people, device, conversation, and message records, plus a GDPR/CCPA data-request endpoint. Authentication is an X-API-KEY header issued and scoped from the Alchemer Digital dashboard; the service is SOC 2 Type 2 and ISO 27001 certified.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/apptentive.png
layout: provider
modified: '2026-07-18'
name: Apptentive
nav: Providers
network: true
overview: 'Apptentive publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Experimental API, Info API, Metrics API, and 1 more. Tagged areas include Company, Enterprise, Mobile, Customer Feedback, and Surveys.


  The Apptentive catalog on APIs.io includes 1 Spectral governance ruleset.


  Apptentive''s developer surface includes authentication, documentation, support, engineering blog, and 22 more developer resources.'
random_paper: 24
rate_limits:
- limit_count: 1
  name: Apptentive Rate Limits
  slug: apptentive-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Apptentive API Rules
  rule_count: 57
  severity_counts:
    error: 51
    hint: 0
    info: 1
    warn: 5
  slug: apptentive-rules
score:
  band: developing
  composite: 42.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.68
      facet: regulatory
      mean: 15.1
      score: 19.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 42.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.26
  coverage:
    artifact_dirs: 32
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.7
  facets:
    access_clarity: 29.8
    contract_governance: 31.8
    contract_quality: 51.7
    developer_ergonomics: 36.6
    discoverability: 73.2
    operational_transparency: 38.1
  previous_composite: 41.6
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    - jurisdiction: US
      standard: ferpa
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.6
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/apptentive/apptentive-2026-07-25T200848.png
security:
- kind: authentication
  name: Apptentive Authentication
  slug: apptentive-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Apptentive Domain Security
  slug: apptentive-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: Apptentive Trust Center
  slug: apptentive-trust-center
  summary_line: AICPA SOC 2 Type 2, ISO 27001, GDPR, CCPA, HIPAA, FERPA
skill_count: 3
skills:
- name: Export Apptentive app metrics
  slug: apptentive-export-app-metrics
- name: Export Apptentive survey responses
  slug: apptentive-export-survey-responses
- name: Submit and track an Apptentive GDPR/CCPA request
  slug: apptentive-gdpr-ccpa-request
slug: apptentive
tags:
- Company
- Enterprise
- Mobile
- Customer Feedback
- Surveys
- Analytics
- Customer Engagement
- Voice of Customer
website: http://apptentive.com
---
