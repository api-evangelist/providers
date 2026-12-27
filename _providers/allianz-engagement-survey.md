---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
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
    auth_clarity: negotiable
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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 27.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Allianz Engagement Survey Agentic Access
  operation_count: 9
  slug: allianz-engagement-survey-agentic-access
  summary_line: 9 operations · 3 acting
api_count: 5
apis:
- baseURL: https://api.allianz.com/engagement/v1
  baseurl_source: declared
  description: Action plan tracking and management operations
  name: Allianz Engagement Survey Action Plans API
  slug: allianz-engagement-survey-action-plans-api
- baseURL: https://api.allianz.com/engagement/v1
  baseurl_source: declared
  description: Survey analytics, reporting, and insights operations
  name: Allianz Engagement Survey Analytics API
  slug: allianz-engagement-survey-analytics-api
- baseURL: https://api.allianz.com/engagement/v1
  baseurl_source: declared
  description: Survey participant and invitation management operations
  name: Allianz Engagement Survey Participants API
  slug: allianz-engagement-survey-participants-api
- baseURL: https://api.allianz.com/engagement/v1
  baseurl_source: declared
  description: Survey response submission and retrieval operations
  name: Allianz Engagement Survey Responses API
  slug: allianz-engagement-survey-responses-api
- baseURL: https://api.allianz.com/engagement/v1
  baseurl_source: declared
  description: Survey lifecycle management operations
  name: Allianz Engagement Survey Surveys API
  slug: allianz-engagement-survey-surveys-api
artifact_total: 83
collections:
- collection_type: open
  name: Allianz Engagement Survey Action Plans API
  slug: open-allianz-engagement-survey-action-plans-api
- collection_type: open
  name: Allianz Engagement Survey Action Plans Analytics API
  slug: open-allianz-engagement-survey-analytics-api
- collection_type: open
  name: Allianz Engagement Survey Action Plans Participants API
  slug: open-allianz-engagement-survey-participants-api
- collection_type: open
  name: Allianz Engagement Survey Action Plans Responses API
  slug: open-allianz-engagement-survey-responses-api
- collection_type: open
  name: Allianz Engagement Survey Action Plans Surveys API
  slug: open-allianz-engagement-survey-surveys-api
common:
- group: agent
  href: https://artifacts.apis.io/allianz-engagement-survey/mcp/allianz-engagement-survey-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/allianz-engagement-survey-mcp.yml
- group: other
  href: https://artifacts.apis.io/allianz-engagement-survey/overlays/allianz-engagement-survey-engagement-survey-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/allianz-engagement-survey-engagement-survey-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/allianz-engagement-survey/agentic-access/allianz-engagement-survey-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/allianz-engagement-survey-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/allianz-engagement-survey/security/allianz-engagement-survey-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/allianz-engagement-survey-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/allianz-engagement-survey/authentication/allianz-engagement-survey-authentication.yml
  title: ''
  type: Authentication
  url: authentication/allianz-engagement-survey-authentication.yml
- group: auth
  href: https://artifacts.apis.io/allianz-engagement-survey/scopes/allianz-engagement-survey-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/allianz-engagement-survey-scopes.yml
- group: company
  title: ''
  type: Website
  url: https://www.allianz.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/allianz
- group: design
  href: https://artifacts.apis.io/allianz-engagement-survey/rules/allianz-engagement-survey-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/allianz-engagement-survey-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/allianz-engagement-survey/vocabulary/allianz-engagement-survey-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/allianz-engagement-survey-vocabulary.yaml
- group: company
  title: ''
  type: Blog
  url: https://www.allianz.com/en/press.html
- group: build
  href: https://artifacts.apis.io/allianz-engagement-survey/packages/allianz-engagement-survey-packages.yml
  title: ''
  type: Packages
  url: packages/allianz-engagement-survey-packages.yml
- group: agent
  href: https://artifacts.apis.io/allianz-engagement-survey/well-known/allianz-engagement-survey-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/allianz-engagement-survey-well-known.yml
- group: agent
  href: https://artifacts.apis.io/allianz-engagement-survey/llms/allianz-engagement-survey-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/allianz-engagement-survey-llms.txt
created: '2024-01-15'
description: The Allianz Engagement Survey API enables management of employee engagement surveys across the Allianz organization. It provides capabilities for survey lifecycle management, participant management, response collection, and analytics reporting to support Allianz's global employee experience initiatives.
examples:
- key_count: 8
  name: Engagement Survey Action Plan Example
  slug: engagement-survey-action-plan-example
- key_count: 2
  name: Engagement Survey Action Plan List Example
  slug: engagement-survey-action-plan-list-example
- key_count: 2
  name: Engagement Survey Add Participants Request Example
  slug: engagement-survey-add-participants-request-example
- key_count: 3
  name: Engagement Survey Add Participants Response Example
  slug: engagement-survey-add-participants-response-example
- key_count: 3
  name: Engagement Survey Answer Example
  slug: engagement-survey-answer-example
- key_count: 4
  name: Engagement Survey Create Action Plan Request Example
  slug: engagement-survey-create-action-plan-request-example
- key_count: 5
  name: Engagement Survey Create Survey Request Example
  slug: engagement-survey-create-survey-request-example
- key_count: 5
  name: Engagement Survey Participant Example
  slug: engagement-survey-participant-example
- key_count: 4
  name: Engagement Survey Participant List Example
  slug: engagement-survey-participant-list-example
- key_count: 4
  name: Engagement Survey Question Score Example
  slug: engagement-survey-question-score-example
- key_count: 2
  name: Engagement Survey Response List Example
  slug: engagement-survey-response-list-example
- key_count: 5
  name: Engagement Survey Survey Analytics Example
  slug: engagement-survey-survey-analytics-example
- key_count: 9
  name: Engagement Survey Survey Example
  slug: engagement-survey-survey-example
- key_count: 4
  name: Engagement Survey Survey List Example
  slug: engagement-survey-survey-list-example
- key_count: 4
  name: Engagement Survey Survey Response Example
  slug: engagement-survey-survey-response-example
features:
- description: Create, configure, publish, and close employee engagement surveys with full lifecycle tracking and audit capabilities.
  name: Survey Lifecycle Management
- description: Manage survey participants, send invitations, track response rates, and send reminders to boost participation across business units.
  name: Participant Management
- description: Collect structured survey responses with support for multiple question types including Likert scales, open text, and multiple choice.
  name: Response Collection
- description: Generate engagement analytics, participation metrics, and comparative reports across departments, regions, and time periods.
  name: Analytics and Reporting
- description: Segment survey results by business unit, geography, role, tenure, and demographic dimensions for targeted insights.
  name: Segmentation
- description: Track and manage action plans created in response to survey insights to drive employee experience improvements.
  name: Action Planning
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/allianz-engagement-survey.png
integrations:
- description: Integration with Workday HCM for automated participant roster management and organizational hierarchy synchronization.
  name: Workday
- description: Survey notifications and reminders delivered through Microsoft Teams to increase employee participation rates.
  name: Microsoft Teams
- description: Export engagement analytics to Power BI for advanced visualization and executive dashboard reporting.
  name: Power BI
json_schemas:
- name: ActionPlanList
  property_count: 2
  slug: allianz-engagement-survey-action-plan-list
- name: ActionPlan
  property_count: 8
  slug: allianz-engagement-survey-action-plan
- name: AddParticipantsRequest
  property_count: 2
  slug: allianz-engagement-survey-add-participants-request
- name: AddParticipantsResponse
  property_count: 3
  slug: allianz-engagement-survey-add-participants-response
- name: CreateActionPlanRequest
  property_count: 4
  slug: allianz-engagement-survey-create-action-plan-request
- name: ParticipantList
  property_count: 4
  slug: allianz-engagement-survey-participant-list
- name: ResponseList
  property_count: 2
  slug: allianz-engagement-survey-response-list
- name: SurveyAnalytics
  property_count: 5
  slug: allianz-engagement-survey-survey-analytics
- name: ActionPlanList
  property_count: 2
  slug: engagement-survey-action-plan-list
- name: ActionPlan
  property_count: 8
  slug: engagement-survey-action-plan
- name: AddParticipantsRequest
  property_count: 2
  slug: engagement-survey-add-participants-request
- name: AddParticipantsResponse
  property_count: 3
  slug: engagement-survey-add-participants-response
- name: Answer
  property_count: 3
  slug: engagement-survey-answer
- name: CreateActionPlanRequest
  property_count: 4
  slug: engagement-survey-create-action-plan-request
- name: CreateSurveyRequest
  property_count: 5
  slug: engagement-survey-create-survey-request
- name: ParticipantList
  property_count: 4
  slug: engagement-survey-participant-list
- name: Participant
  property_count: 5
  slug: engagement-survey-participant
- name: QuestionScore
  property_count: 4
  slug: engagement-survey-question-score
- name: ResponseList
  property_count: 2
  slug: engagement-survey-response-list
- name: SurveyAnalytics
  property_count: 5
  slug: engagement-survey-survey-analytics
- name: SurveyList
  property_count: 4
  slug: engagement-survey-survey-list
- name: SurveyResponse
  property_count: 4
  slug: engagement-survey-survey-response
- name: Survey
  property_count: 9
  slug: engagement-survey-survey
json_structures:
- name: Engagement Survey Action Plan List Structure
  property_count: 2
  slug: engagement-survey-action-plan-list-structure
- name: Engagement Survey Action Plan Structure
  property_count: 8
  slug: engagement-survey-action-plan-structure
- name: Engagement Survey Add Participants Request Structure
  property_count: 2
  slug: engagement-survey-add-participants-request-structure
- name: Engagement Survey Add Participants Response Structure
  property_count: 3
  slug: engagement-survey-add-participants-response-structure
- name: Engagement Survey Answer Structure
  property_count: 3
  slug: engagement-survey-answer-structure
- name: Engagement Survey Create Action Plan Request Structure
  property_count: 4
  slug: engagement-survey-create-action-plan-request-structure
- name: Engagement Survey Create Survey Request Structure
  property_count: 5
  slug: engagement-survey-create-survey-request-structure
- name: Engagement Survey Participant List Structure
  property_count: 4
  slug: engagement-survey-participant-list-structure
- name: Engagement Survey Participant Structure
  property_count: 5
  slug: engagement-survey-participant-structure
- name: Engagement Survey Question Score Structure
  property_count: 4
  slug: engagement-survey-question-score-structure
- name: Engagement Survey Response List Structure
  property_count: 2
  slug: engagement-survey-response-list-structure
- name: Engagement Survey Survey Analytics Structure
  property_count: 5
  slug: engagement-survey-survey-analytics-structure
- name: Engagement Survey Survey List Structure
  property_count: 4
  slug: engagement-survey-survey-list-structure
- name: Engagement Survey Survey Response Structure
  property_count: 4
  slug: engagement-survey-survey-response-structure
- name: Engagement Survey Survey Structure
  property_count: 9
  slug: engagement-survey-survey-structure
jsonld:
- class_count: 16
  name: Allianz Engagement Survey Context
  property_count: 38
  slug: allianz-engagement-survey-context
layout: provider
modified: '2026-06-20'
name: Allianz Engagement Survey
nav: Providers
network: true
overview: 'Allianz Engagement Survey is listed with 5 APIs on the [APIs.io](https://apis.io/) network, including Action Plans API, Analytics API, Participants API, and 2 more. Tagged areas include Analytics, Enterprise, Human Resources, Insurance, and Surveys.


  The Allianz Engagement Survey catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Allianz Engagement Survey''s developer surface includes authentication, engineering blog, and 12 more developer resources.'
random_paper: 14
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Allianz Engagement Survey — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: allianz-engagement-survey-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 73
  extends:
  - spectral:oas
  name: Allianz Engagement Survey API Rules
  rule_count: 32
  severity_counts:
    error: 15
    hint: 0
    info: 2
    warn: 15
  slug: allianz-engagement-survey-spectral-rules
scopes:
- name: Allianz Engagement Survey Scopes
  scope_count: 5
  slug: allianz-engagement-survey-scopes
  summary_line: 5 scopes · clientCredentials
score:
  band: emerging
  composite: 24.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.43
      facet: regulatory
      mean: 16.6
      score: 19.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 25.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.89
  coverage:
    artifact_dirs: 25
    catalog_earned: 69.0
    catalog_earned_first_party: 0.0
    catalog_gap: 46.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 31.8
    contract_quality: 35.7
    developer_ergonomics: 23.3
    discoverability: 71.4
    operational_transparency: 4.8
  previous_composite: 24.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 6
      marker_coverage: 100.0
      total: 6
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 19.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/allianz-engagement-survey/allianz-engagement-survey-2026-07-25T195701.png
security:
- kind: authentication
  name: Allianz Engagement Survey Authentication
  slug: allianz-engagement-survey-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Allianz Engagement Survey Domain Security
  slug: allianz-engagement-survey-domain-security
  summary_line: TLSv1.3 · DMARC
slug: allianz-engagement-survey
tags:
- Analytics
- Enterprise
- Human Resources
- Insurance
- Surveys
- Employee Experience
use_cases:
- description: Run company-wide annual employee engagement surveys to measure satisfaction, commitment, and advocacy across all Allianz entities.
  name: Annual Engagement Survey
- description: Deploy frequent short pulse surveys to track engagement trends and respond quickly to changing employee sentiment.
  name: Pulse Surveys
- description: Capture new employee experience feedback during onboarding to improve the joining experience and early retention.
  name: Onboarding Surveys
- description: Collect departing employee feedback to understand attrition drivers and improve retention strategies.
  name: Exit Surveys
website: https://www.allianz.com/
---
