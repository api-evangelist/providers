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
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: HappyOrNot Agentic Access
  operation_count: 22
  slug: happyornot-agentic-access
  summary_line: 22 operations
api_count: 1
apis:
- baseURL: https://api.happy-or-not.com/v2/
  baseurl_source: declared
  description: Endpoints and data definitions related to alert comments which have been written for alerts
  name: HappyOrNot Alert Comments API
  phrasing_intents:
  - id: listAlertComments
    intent: List comments left on alert reports
    question: What feedback have people left in comments on my alerts?
  phrasing_ops: 1
  slug: happyornot-alert-comments-api
- baseURL: https://api.happy-or-not.com/v2/
  baseurl_source: declared
  description: Endpoints and data definitions related to alert specifications based on which alerts are triggered
  name: HappyOrNot Alert Specifications API
  phrasing_intents:
  - id: listAlertSpecifications
    intent: List alert specifications
    question: What alert specifications are configured for my feedback surveys?
  phrasing_ops: 1
  slug: happyornot-alert-specifications-api
- baseURL: https://api.happy-or-not.com/v2/
  baseurl_source: declared
  description: Endpoints and data definitions related to alerts which have been triggered by incoming feedback, based on alert specfications
  name: HappyOrNot Alerts API
  phrasing_intents:
  - id: listAlerts
    intent: List alerts triggered at an experience point
    question: Which alerts have been triggered for my experience point?
  phrasing_ops: 1
  slug: happyornot-alerts-api
- baseURL: https://api.happy-or-not.com/v2/
  baseurl_source: declared
  description: Button feedback related endpoints and data definitions
  name: HappyOrNot Button Feedbacks API
  phrasing_intents:
  - id: listButtonFeedbacks
    intent: List button feedbacks from a survey
    question: What did customers feel about our service at a survey location?
  phrasing_ops: 1
  slug: happyornot-button-feedbacks-api
- baseURL: https://api.happy-or-not.com/v2/
  baseurl_source: declared
  description: Contact details data endpoints and data definitions
  name: HappyOrNot Contact Details API
  phrasing_intents:
  - id: listContactDetails
    intent: List contact details from feedback
    question: Can I export the names and emails from feedback as CSV?
  phrasing_ops: 1
  slug: happyornot-contact-details-api
- baseURL: https://api.happy-or-not.com/v2/
  baseurl_source: declared
  description: Endpoints and data definitions related to custom data fields
  name: HappyOrNot Custom Data Fields API
  phrasing_intents:
  - id: listCustomDataFields
    intent: List custom data fields for an experience point
    question: What custom data fields are defined for an experience point?
  - id: listCompanyCustomDataFields
    intent: List custom data fields for the company
    question: Which custom data fields does the company have?
  phrasing_ops: 2
  slug: happyornot-custom-data-fields-api
- baseURL: https://api.happy-or-not.com/v2/
  baseurl_source: declared
  description: Demographics data endpoints and data definitions
  name: HappyOrNot Demographics API
  phrasing_intents:
  - id: listDemographics
    intent: List demographics from feedback
    question: What age and gender demographics are behind feedback at an experience point?
  phrasing_ops: 1
  slug: happyornot-demographics-api
- baseURL: https://api.happy-or-not.com/v2/
  baseurl_source: declared
  description: Experience points and groups related endpoints and data definitions
  name: HappyOrNot Experience Points API
  phrasing_intents:
  - id: listExperiencePoints
    intent: List experience points and groups
    question: What experience points and groups do I have defined in HappyOrNot?
  phrasing_ops: 1
  slug: happyornot-experience-points-api
- baseURL: https://api.happy-or-not.com/v2/
  baseurl_source: declared
  description: Follow-up feedback related endpoints and data definitions
  name: HappyOrNot Follow Up Feedbacks API
  phrasing_intents:
  - id: listFollowupFeedbacks
    intent: List follow-up feedbacks
    question: Can I pull follow-up feedbacks left by guests after a smiley visit?
  phrasing_ops: 1
  slug: happyornot-follow-up-feedbacks-api
- baseURL: https://api.happy-or-not.com/v2/
  baseurl_source: declared
  description: Endpoints and data definitions related to localizations for selectable options for follow ups in surveys
  name: HappyOrNot Follow Up Option Localizations API
  phrasing_intents:
  - id: listFollowupOptionLocalizations
    intent: List follow-up option localizations
    question: What follow-up options are available in a given language?
  phrasing_ops: 1
  slug: happyornot-follow-up-option-localizations-api
- baseURL: https://api.happy-or-not.com/v2/
  baseurl_source: declared
  description: Endpoints and data definitions related to selectable options for follow ups in surveys
  name: HappyOrNot Follow Up Options API
  phrasing_intents:
  - id: listFollowupOptions
    intent: List follow-up options
    question: What follow-up options can I offer after a smiley survey?
  phrasing_ops: 1
  slug: happyornot-follow-up-options-api
- baseURL: https://api.happy-or-not.com/v2/
  baseurl_source: declared
  description: Endpoints and data definitions related to localizations for questions used for follow ups in surveys
  name: HappyOrNot Follow Up Question Localizations API
  phrasing_intents:
  - id: listFollowupQuestionLocalizations
    intent: List follow-up question localizations
    question: Which languages are follow-up questions available in?
  phrasing_ops: 1
  slug: happyornot-follow-up-question-localizations-api
- baseURL: https://api.happy-or-not.com/v2/
  baseurl_source: declared
  description: Endpoints and data definitions related to questions used for follow ups in surveys
  name: HappyOrNot Follow Up Questions API
  phrasing_intents:
  - id: listFollowupQuestions
    intent: List follow-up questions
    question: What follow-up questions can I ask after a smiley interaction?
  phrasing_ops: 1
  slug: happyornot-follow-up-questions-api
- baseURL: https://api.happy-or-not.com/v2/
  baseurl_source: declared
  description: Metadata related endpoints and daa definitions
  name: HappyOrNot Metadata API
  phrasing_intents:
  - id: listMetadata
    intent: List feedback metadata
    question: Can I get metadata for all feedback from a survey?
  phrasing_ops: 1
  slug: happyornot-metadata-api
- baseURL: https://api.happy-or-not.com/v2/
  baseurl_source: declared
  description: Endpoints and data definitions related to localizations for question used in surveys
  name: HappyOrNot Question Localizations API
  phrasing_intents:
  - id: listQuestionLocalizations
    intent: List question localizations
    question: How do I get the localized text of a survey question?
  phrasing_ops: 1
  slug: happyornot-question-localizations-api
- baseURL: https://api.happy-or-not.com/v2/
  baseurl_source: declared
  description: Endpoints and data definitions related to questions used in surveys
  name: HappyOrNot Questions API
  phrasing_intents:
  - id: listQuestions
    intent: List all questions
    question: What questions are configured for my surveys?
  phrasing_ops: 1
  slug: happyornot-questions-api
- baseURL: https://api.happy-or-not.com/v2/
  baseurl_source: declared
  description: Endpoints and data definitions related to smileys
  name: HappyOrNot Smileys API
  phrasing_intents:
  - id: listSmileys
    intent: List smileys
    question: Which smileys are registered in HappyOrNot Analytics?
  phrasing_ops: 1
  slug: happyornot-smileys-api
- baseURL: https://api.happy-or-not.com/v2/
  baseurl_source: declared
  description: Surveys related endpoints and data definitions
  name: HappyOrNot Surveys API
  phrasing_intents:
  - id: listSurveys
    intent: List all surveys
    question: What surveys are configured in HappyOrNot Analytics?
  phrasing_ops: 1
  slug: happyornot-surveys-api
- baseURL: https://api.happy-or-not.com/v2/
  baseurl_source: declared
  description: Text feedback related endpoints and data definitions
  name: HappyOrNot Text Feedbacks API
  phrasing_intents:
  - id: listTextFeedbacks
    intent: List text feedbacks from an experience point
    question: Can I export text feedbacks from a survey as CSV?
  phrasing_ops: 1
  slug: happyornot-text-feedbacks-api
- baseURL: https://api.happy-or-not.com/v2/
  baseurl_source: declared
  description: Token introspection including token scopes
  name: HappyOrNot Token Introspection API
  phrasing_intents:
  - id: getTokenIntrospect
    intent: Get metadata about an access token
    question: What scopes and status does my access token have?
  phrasing_ops: 1
  slug: happyornot-token-introspection-api
- baseURL: https://api.happy-or-not.com/v2/
  baseurl_source: declared
  description: Endpoints and data definitions related to users
  name: HappyOrNot Users API
  phrasing_intents:
  - id: listUsers
    intent: List users of HappyOrNot Analytics
    question: Which users have accounts in HappyOrNot Analytics?
  phrasing_ops: 1
  slug: happyornot-users-api
arazzos:
- description: Walk the experience-point tree, resolve surveys, then pull button feedback for a period.
  name: Resolve an experience point and fetch its button feedback
  slug: happyornot-fetch-feedback
- description: Read alert specifications, poll triggered alerts, then read their comments.
  name: Monitor HappyOrNot alerts
  slug: happyornot-monitor-alerts
artifact_total: 76
collections:
- collection_type: open
  name: HappyOrNot Customer API v2 alert-comments API
  slug: open-happyornot-alert-comments-api
- collection_type: open
  name: HappyOrNot Customer API v2 alert-comments alert-specifications API
  slug: open-happyornot-alert-specifications-api
- collection_type: open
  name: HappyOrNot Customer API v2 alert-comments alerts API
  slug: open-happyornot-alerts-api
- collection_type: open
  name: HappyOrNot Customer API v2 alert-comments button-feedbacks API
  slug: open-happyornot-button-feedbacks-api
- collection_type: open
  name: HappyOrNot Customer API v2 alert-comments contact-details API
  slug: open-happyornot-contact-details-api
- collection_type: open
  name: HappyOrNot Customer API v2 alert-comments custom-data-fields API
  slug: open-happyornot-custom-data-fields-api
- collection_type: open
  name: HappyOrNot Customer API v2 alert-comments demographics API
  slug: open-happyornot-demographics-api
- collection_type: open
  name: HappyOrNot Customer API v2 alert-comments experience-points API
  slug: open-happyornot-experience-points-api
- collection_type: open
  name: HappyOrNot Customer API v2 alert-comments follow-up-feedbacks API
  slug: open-happyornot-follow-up-feedbacks-api
- collection_type: open
  name: HappyOrNot Customer API v2 alert-comments follow-up-option-localizations API
  slug: open-happyornot-follow-up-option-localizations-api
- collection_type: open
  name: HappyOrNot Customer API v2 alert-comments follow-up-options API
  slug: open-happyornot-follow-up-options-api
- collection_type: open
  name: HappyOrNot Customer API v2 alert-comments follow-up-question-localizations API
  slug: open-happyornot-follow-up-question-localizations-api
- collection_type: open
  name: HappyOrNot Customer API v2 alert-comments follow-up-questions API
  slug: open-happyornot-follow-up-questions-api
- collection_type: open
  name: HappyOrNot Customer API v2 alert-comments metadata API
  slug: open-happyornot-metadata-api
- collection_type: open
  name: HappyOrNot Customer API v2 alert-comments question-localizations API
  slug: open-happyornot-question-localizations-api
- collection_type: open
  name: HappyOrNot Customer API v2 alert-comments questions API
  slug: open-happyornot-questions-api
- collection_type: open
  name: HappyOrNot Customer API v2 alert-comments smileys API
  slug: open-happyornot-smileys-api
- collection_type: open
  name: HappyOrNot Customer API v2 alert-comments surveys API
  slug: open-happyornot-surveys-api
- collection_type: open
  name: HappyOrNot Customer API v2 alert-comments text-feedbacks API
  slug: open-happyornot-text-feedbacks-api
- collection_type: open
  name: HappyOrNot Customer API v2 alert-comments token-introspection API
  slug: open-happyornot-token-introspection-api
- collection_type: open
  name: HappyOrNot Customer API v2 alert-comments users API
  slug: open-happyornot-users-api
common:
- group: agent
  href: https://artifacts.apis.io/happyornot/agentic-access/happyornot-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/happyornot-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/happyornot/finops/happyornot-finops.yml
  title: ''
  type: FinOps
  url: finops/happyornot-finops.yml
- group: design
  href: https://artifacts.apis.io/happyornot/rules/happyornot-rules.yml
  title: ''
  type: Spectral
  url: rules/happyornot-rules.yml
- group: design
  href: https://artifacts.apis.io/happyornot/json-ld/happyornot-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/happyornot-context.jsonld
- group: design
  href: https://artifacts.apis.io/happyornot/vocabulary/happyornot-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/happyornot-vocabulary.yml
- group: other
  href: https://artifacts.apis.io/happyornot/hosts/happyornot-hosts.yml
  title: ''
  type: Hosts
  url: hosts/happyornot-hosts.yml
- group: build
  href: https://artifacts.apis.io/happyornot/integrations/happyornot-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/happyornot-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/happyornot/vendors/happyornot-vendors.yml
  title: ''
  type: Vendors
  url: vendors/happyornot-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.happy-or-not.com/en/about-us/news/
- group: commercial
  href: https://artifacts.apis.io/happyornot/plans/happyornot-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/happyornot-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/happyornot/capabilities/happyornot-capability-edges.yml
  title: HappyOrNot Business Capability Map
  type: CapabilityMap
  url: capabilities/happyornot-capability-edges.yml
- group: docs
  href: https://artifacts.apis.io/happyornot/openapi/_original/happyornot-openapi-original.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/happyornot-openapi-original.yml
- group: other
  href: https://artifacts.apis.io/happyornot/overlays/happyornot-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/happyornot-openapi-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/happyornot/authentication/happyornot-authentication.yml
  title: ''
  type: Authentication
  url: authentication/happyornot-authentication.yml
- group: auth
  href: https://artifacts.apis.io/happyornot/security/happyornot-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/happyornot-domain-security.yml
- group: design
  href: https://artifacts.apis.io/happyornot/conventions/happyornot-conventions.yml
  title: ''
  type: Conventions
  url: conventions/happyornot-conventions.yml
- group: design
  href: https://artifacts.apis.io/happyornot/errors/happyornot-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/happyornot-problem-types.yml
- group: design
  href: https://artifacts.apis.io/happyornot/lifecycle/happyornot-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/happyornot-lifecycle.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://happyornot.github.io/docs/api-v1/
- group: operate
  href: https://artifacts.apis.io/happyornot/changelog/happyornot-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/happyornot-changelog.yml
- group: design
  href: https://artifacts.apis.io/happyornot/data-model/happyornot-data-model.yml
  title: ''
  type: DataModel
  url: data-model/happyornot-data-model.yml
- group: design
  href: https://artifacts.apis.io/happyornot/conformance/happyornot-conformance.yml
  title: ''
  type: Conformance
  url: conformance/happyornot-conformance.yml
- group: agent
  href: https://artifacts.apis.io/happyornot/mcp/happyornot-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/happyornot-mcp.yml
- group: agent
  href: https://artifacts.apis.io/happyornot/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/happyornot/arazzo/happyornot-fetch-feedback.yml
  title: Resolve an experience point and fetch its button feedback
  type: Arazzo
  url: arazzo/happyornot-fetch-feedback.yml
- group: design
  href: https://artifacts.apis.io/happyornot/arazzo/happyornot-monitor-alerts.yml
  title: Monitor HappyOrNot alerts
  type: Arazzo
  url: arazzo/happyornot-monitor-alerts.yml
- group: agent
  href: https://artifacts.apis.io/happyornot/well-known/happyornot-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/happyornot-well-known.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://happyornot.github.io/docs/
- group: docs
  title: ''
  type: Documentation
  url: https://happyornot.github.io/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://api.happy-or-not.com/v2/
- group: start
  title: ''
  type: GettingStarted
  url: https://happyornot.github.io/docs/
- group: operate
  title: ''
  type: Support
  url: https://support.happy-or-not.com/
- group: company
  title: ''
  type: Blog
  url: https://www.happy-or-not.com/en/resources/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/happyornot
- group: commercial
  title: ''
  type: Pricing
  url: https://www.happy-or-not.com/en/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://reporting.happy-or-not.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.happy-or-not.com/en/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.happy-or-not.com/en/privacy-policy/
- group: company
  title: ''
  type: Website
  url: https://www.happy-or-not.com
- group: commercial
  href: https://artifacts.apis.io/happyornot/terms/happyornot-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/happyornot-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/happyornot/privacy/happyornot-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/happyornot-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/happyornot/deprecation/happyornot-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/happyornot-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/happyornot/eligibility/happyornot-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/happyornot-eligibility.yml
created: '2026-07-17'
description: HappyOrNot is a Finnish customer-experience feedback company known for its Smiley Terminal, Smiley Touch and Smiley Digital feedback devices used across retail, airports, healthcare, public sector and workplaces. Its read-only Customer API v2 lets applications and BI tools pull raw feedback data — button (smiley/NPS) ratings, follow-up selections, freeform text, AI demographics, contact-request details and metadata — together with the experience points, groups, surveys, questions, smileys, users and alerts that produce it. Authentication is a package-scoped API token (X-HON-API-Token header or auth query parameter); responses are JSON or CSV, paged with offset/limit and an X-More-Available header. The API is documented with an OpenAPI 3.1 specification and integrates with Power BI, Tableau, Salesforce, Medallia, Qualtrics and Zapier.
finops:
- has_sources: true
  method: derived
  name: HappyOrNot Finops
  primary_unit: ''
  service_category: ''
  slug: happyornot-finops
  template: true
image: https://www.happy-or-not.com/wp-content/uploads/2021/03/HappyOrNot-logo.png
json_schemas:
- name: AlertComment
  property_count: 5
  slug: happyornot-alert-comment
- name: Alert
  property_count: 11
  slug: happyornot-alert
- name: AlertSpecification
  property_count: 5
  slug: happyornot-alert-specification
- name: ButtonFeedback
  property_count: 10
  slug: happyornot-button-feedback
- name: CompanyCustomDataField
  property_count: 4
  slug: happyornot-company-custom-data-field
- name: ContactDetails
  property_count: 12
  slug: happyornot-contact-details
- name: CustomDataField
  property_count: 3
  slug: happyornot-custom-data-field
- name: Demographics
  property_count: 10
  slug: happyornot-demographics
- name: ExperiencePoint
  property_count: 4
  slug: happyornot-experience-point
- name: FollowupFeedback
  property_count: 13
  slug: happyornot-followup-feedback
- name: FollowupOptionLocalization
  property_count: 3
  slug: happyornot-followup-option-localization
- name: FollowupOption
  property_count: 3
  slug: happyornot-followup-option
- name: FollowupQuestionLocalization
  property_count: 3
  slug: happyornot-followup-question-localization
- name: FollowupQuestion
  property_count: 4
  slug: happyornot-followup-question
- name: Metadata
  property_count: 10
  slug: happyornot-metadata
- name: QuestionLocalization
  property_count: 3
  slug: happyornot-question-localization
- name: Question
  property_count: 3
  slug: happyornot-question
- name: Smiley
  property_count: 5
  slug: happyornot-smiley
- name: Survey
  property_count: 8
  slug: happyornot-survey
- name: TextFeedback
  property_count: 17
  slug: happyornot-text-feedback
- name: TokenIntrospection
  property_count: 3
  slug: happyornot-token-introspection
- name: User
  property_count: 11
  slug: happyornot-user
jsonld:
- class_count: 22
  name: Happyornot Context
  property_count: 68
  slug: happyornot-context
layout: provider
modified: '2026-07-19'
name: HappyOrNot
nav: Providers
network: true
overview: 'HappyOrNot publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 21 APIs, including Alert Comments API, Alert Specifications API, Alerts API, and 18 more. Tagged areas include Company, Enterprise, Customer Experience, Customer Feedback, and Surveys.


  The HappyOrNot catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  HappyOrNot''s developer surface includes authentication, changelog, documentation, API reference, getting-started guide, support, engineering blog, and 36 more developer resources.'
plans:
- name: HappyOrNot Plans Pricing
  plan_count: 3
  slug: happyornot-plans-pricing
random_paper: 28
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: HappyOrNot API Rules
  rule_count: 65
  severity_counts:
    error: 58
    hint: 0
    info: 1
    warn: 6
  slug: happyornot-rules
score:
  band: strong
  composite: 57.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.79
      facet: regulatory
      mean: 15.1
      score: 20.4
      weight: 0.15
    base: 56.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.96
  coverage:
    artifact_dirs: 44
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 53.2
    contract_governance: 35.6
    contract_quality: 72.8
    developer_ergonomics: 57.6
    discoverability: 75.0
    operational_transparency: 31.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - finland
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 56.9
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 21
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/happyornot/happyornot-2026-07-25T220655.png
security:
- kind: authentication
  name: HappyOrNot Authentication
  slug: happyornot-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: HappyOrNot Domain Security
  slug: happyornot-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: export-a-full-happyornot-feedback-dataset
  slug: happyornot-export-feedback-dataset
  url: https://artifacts.apis.io/happyornot/skills/happyornot-export-feedback-dataset.md
- name: fetch-happyornot-button-feedback-for-a-location
  slug: happyornot-fetch-button-feedback
  url: https://artifacts.apis.io/happyornot/skills/happyornot-fetch-button-feedback.md
- name: monitor-happyornot-alerts
  slug: happyornot-monitor-alerts
  url: https://artifacts.apis.io/happyornot/skills/happyornot-monitor-alerts.md
slug: happyornot
tags:
- Company
- Enterprise
- Customer Experience
- Customer Feedback
- Surveys
- Analytics
- Voice of Customer
- Retail
- Feedback
website: https://www.happy-or-not.com
---
