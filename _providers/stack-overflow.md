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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: documented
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
    pagination_ratio: paginated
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
  score: 38.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: Stack Overflow Agentic Access
  operation_count: 37
  slug: stack-overflow-agentic-access
  summary_line: 37 operations · 8 acting
api_count: 2
apis:
- baseURL: https://api.stackoverflowteams.com/v3
  baseurl_source: contract
  description: Operations for managing answers to questions in a Teams workspace.
  name: Stack Overflow Answers API
  phrasing_intents:
  - id: getTeamAnswers
    intent: Get answers to a team question
    question: What answers have been posted to a question in my team's workspace?
  - id: createTeamAnswer
    intent: Answer a question in a team workspace
    question: How do I post an answer to a question in our team's workspace?
  - id: getAnswersForQuestion
    intent: Get answers to several questions
    question: How do I fetch the answers to a list of Stack Overflow questions in one call?
  - id: getAnswers
    intent: List all public answers
    question: What are the newest answers across all of Stack Overflow?
  - id: getAnswersByIds
    intent: Get answers by ID
    question: Can I fetch specific answers by their IDs?
  - id: getAnswersByUser
    intent: List answers by user
    question: Who has posted answers on Stack Overflow, and which ones?
  phrasing_ops: 6
  slug: stack-overflow-answers-api
- baseURL: https://api.stackoverflowteams.com/v3
  baseurl_source: contract
  description: Operations for managing knowledge articles in a Teams workspace.
  name: Stack Overflow Articles API
  phrasing_intents:
  - id: getTeamArticles
    intent: List knowledge articles in a team
    question: What documentation articles exist in my team's knowledge base?
  - id: createTeamArticle
    intent: Create a knowledge article
    question: How do I add a new article to my team's knowledge base?
  - id: getTeamArticle
    intent: Get one team article
    question: How do I read a single knowledge article by ID?
  - id: updateTeamArticle
    intent: Edit a knowledge article
    question: How do I edit an existing article in my team's knowledge base?
  phrasing_ops: 4
  slug: stack-overflow-articles-api
- baseURL: https://api.stackexchange.com/2.3
  baseurl_source: declared
  description: Operations for retrieving badge information on Stack Overflow.
  name: Stack Overflow Badges API
  phrasing_intents:
  - id: getBadges
    intent: List all Stack Overflow badges
    question: What bronze, silver and gold badges can users earn on Stack Overflow?
  phrasing_ops: 1
  slug: stack-overflow-badges-api
- baseURL: https://api.stackexchange.com/2.3
  baseurl_source: declared
  description: Operations for retrieving and writing comments on Stack Overflow posts.
  name: Stack Overflow Comments API
  phrasing_intents:
  - id: getComments
    intent: List comments on posts
    question: Can I see all comments on Stack Overflow posts sorted by date?
  phrasing_ops: 1
  slug: stack-overflow-comments-api
- baseURL: https://api.stackoverflowteams.com/v3
  baseurl_source: contract
  description: Operations for managing questions in a Stack Overflow for Teams workspace.
  name: Stack Overflow Questions API
  phrasing_intents:
  - id: getTeamQuestions
    intent: List questions in a Teams workspace
    question: How do I list questions in my Stack Overflow for Teams workspace?
  - id: createTeamQuestion
    intent: Ask a question in a team workspace
    question: How do I ask a new question in a team workspace?
  - id: getTeamQuestion
    intent: Get one question from a team workspace
    question: How do I read a single question from my team workspace?
  - id: updateTeamQuestion
    intent: Edit a question in a team workspace
    question: How do I edit an existing question in a team workspace?
  - id: getTeamAnswers
    intent: List answers to a team question
    question: How do I see all answers to a question in my team workspace?
  - id: getQuestions
    intent: List questions on Stack Overflow
    question: Which questions on Stack Overflow have no upvoted or accepted answers?
  - id: getQuestionsByIds
    intent: Get questions by ID
    question: How do I fetch several questions by their IDs at once?
  - id: getAnswersForQuestion
    intent: Get answers to several questions
    question: How do I get the answers to a batch of questions by their IDs?
  phrasing_ops: 11
  slug: stack-overflow-questions-api
- baseURL: https://api.stackexchange.com/2.3
  baseurl_source: declared
  description: Operations for searching Stack Overflow questions and content.
  name: Stack Overflow Search API
  phrasing_intents:
  - id: searchQuestions
    intent: Search questions by title or tag
    question: How do I find questions tagged with a particular language?
  - id: searchAdvanced
    intent: Advanced search with filters
    question: How do I find questions with accepted answers and a minimum number of answers?
  - id: findSimilarQuestions
    intent: Find questions similar to a title
    question: How can I find existing questions like the one I'm about to post?
  phrasing_ops: 3
  slug: stack-overflow-search-api
- baseURL: https://api.stackoverflowteams.com/v3
  baseurl_source: contract
  description: Operations for managing Subject Matter Experts (SMEs) for tags in a Teams workspace.
  name: Stack Overflow SMEs API
  phrasing_intents:
  - id: getTagSMEs
    intent: List the SMEs assigned to a tag
    question: Who are the subject matter experts assigned to a particular tag?
  - id: addTagSME
    intent: Assign an SME to a tag
    question: How do I assign an expert to a tag so questions get routed to them?
  phrasing_ops: 2
  slug: stack-overflow-smes-api
- baseURL: https://api.stackoverflowteams.com/v3
  baseurl_source: contract
  description: Operations for managing tags in a Teams workspace.
  name: Stack Overflow Tags API
  phrasing_intents:
  - id: getTeamTags
    intent: List tags used in a team workspace
    question: Which tags are in use in my team's Stack Overflow for Teams workspace?
  - id: createTeamTag
    intent: Create a tag in a team workspace
    question: How do I add a new tag to my team's workspace?
  - id: getTagSMEs
    intent: List subject matter experts for a tag
    question: Who are the subject matter experts assigned to a tag in my team workspace?
  - id: getTags
    intent: List all Stack Overflow tags
    question: What tags exist on Stack Overflow?
  - id: getTagInfo
    intent: Get detailed info for several tags
    question: How do I get detailed info about several tags at once?
  phrasing_ops: 5
  slug: stack-overflow-tags-api
- baseURL: https://api.stackoverflowteams.com/v3
  baseurl_source: contract
  description: Operations for managing user groups in a Teams workspace.
  name: Stack Overflow User Groups API
  phrasing_intents:
  - id: getTeamUserGroups
    intent: List user groups in a team
    question: Which user groups exist in my Stack Overflow for Teams workspace?
  - id: createTeamUserGroup
    intent: Create a user group in a team
    question: How do I create a new user group for my team?
  phrasing_ops: 2
  slug: stack-overflow-user-groups-api
- baseURL: https://api.stackoverflowteams.com/v3
  baseurl_source: contract
  description: Operations for managing users in a Teams workspace.
  name: Stack Overflow Users API
  phrasing_intents:
  - id: getTeamUsers
    intent: List users in a Teams workspace
    question: Who are the members of my Stack Overflow for Teams workspace?
  - id: getTeamUser
    intent: Get one user in a Teams workspace
    question: What profile does a specific user have in my Teams workspace?
  - id: getUsers
    intent: Search Stack Overflow users
    question: How do I find users on Stack Overflow by name?
  - id: getUsersByIds
    intent: Get users by ID
    question: Can I fetch several Stack Overflow users at once by their IDs?
  - id: getAuthenticatedUser
    intent: Get my own Stack Overflow profile
    question: How do I see the profile of the user my OAuth token belongs to?
  - id: getQuestionsByUser
    intent: List questions asked by users
    question: Which questions has a particular user posted?
  - id: getAnswersByUser
    intent: List answers posted by users
    question: What answers has a user posted?
  phrasing_ops: 7
  slug: stack-overflow-users-api
artifact_total: 35
collections:
- collection_type: open
  name: Stack Overflow for Teams Answers API
  slug: open-stack-overflow-answers-api
- collection_type: open
  name: Stack Overflow for Teams Answers Articles API
  slug: open-stack-overflow-articles-api
- collection_type: open
  name: Stack Overflow for Teams Answers Badges API
  slug: open-stack-overflow-badges-api
- collection_type: open
  name: Stack Overflow for Teams Answers Comments API
  slug: open-stack-overflow-comments-api
- collection_type: open
  name: Stack Overflow for Teams API
  slug: open-stack-overflow-for-teams
- collection_type: open
  name: Stack Overflow for Teams Answers Questions API
  slug: open-stack-overflow-questions-api
- collection_type: open
  name: Stack Overflow for Teams Answers Search API
  slug: open-stack-overflow-search-api
- collection_type: open
  name: Stack Overflow for Teams Answers SMEs API
  slug: open-stack-overflow-smes-api
- collection_type: open
  name: Stack Overflow for Teams Answers Tags API
  slug: open-stack-overflow-tags-api
- collection_type: open
  name: Stack Overflow for Teams Answers User Groups API
  slug: open-stack-overflow-user-groups-api
- collection_type: open
  name: Stack Overflow for Teams Answers Users API
  slug: open-stack-overflow-users-api
- collection_type: open
  name: Stack Overflow API
  slug: open-stack-overflow
common:
- group: commercial
  href: https://artifacts.apis.io/stack-overflow/plans/stack-overflow-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/stack-overflow-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/stack-overflow/rate-limits/stack-overflow-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/stack-overflow-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/stack-overflow/finops/stack-overflow-finops.yml
  title: ''
  type: FinOps
  url: finops/stack-overflow-finops.yml
- group: other
  href: https://artifacts.apis.io/stack-overflow/capabilities/stack-overflow-capability-edges.yml
  title: Stack Overflow Business Capability Map
  type: CapabilityMap
  url: capabilities/stack-overflow-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/stack-overflow/vendor-facets/stack-overflow-vendor-facets.yml
  title: ''
  type: VendorFacets
  url: vendor-facets/stack-overflow-vendor-facets.yml
- group: agent
  href: https://artifacts.apis.io/stack-overflow/agentic-access/stack-overflow-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/stack-overflow-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/stack-overflow/security/stack-overflow-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stack-overflow-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/stack-overflow/authentication/stack-overflow-authentication.yml
  title: ''
  type: Authentication
  url: authentication/stack-overflow-authentication.yml
- group: auth
  href: https://artifacts.apis.io/stack-overflow/scopes/stack-overflow-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/stack-overflow-scopes.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/stackexchange
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/stack-overflow
- group: company
  title: ''
  type: Website
  url: https://stackoverflow.com
- group: company
  title: ''
  type: Blog
  url: https://stackoverflow.blog/
- group: auth
  title: ''
  type: Authentication
  url: https://api.stackexchange.com/docs/authentication
- group: start
  title: ''
  type: Signup
  url: http://stackapps.com/apps/oauth/register
- group: commercial
  title: ''
  type: TermsOfService
  url: https://stackexchange.com/legal/api-terms-of-use
- group: design
  href: https://artifacts.apis.io/stack-overflow/json-ld/stack-overflow-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/stack-overflow-context.jsonld
- group: docs
  href: https://artifacts.apis.io/stack-overflow/json-schema/stack-overflow-question-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/stack-overflow-question-schema.json
- group: design
  href: https://artifacts.apis.io/stack-overflow/vocabulary/stack-overflow-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/stack-overflow-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/stack-overflow/rules/stack-overflow-rules.yml
  title: ''
  type: SpectralRules
  url: rules/stack-overflow-rules.yml
- group: commercial
  href: https://artifacts.apis.io/stack-overflow/terms/stack-overflow-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/stack-overflow-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/stack-overflow/data-license/stack-overflow-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/stack-overflow-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/stackexchange/stack-overflow-for-agents-claude-plugin
created: '2026-05-02'
description: 'Stack Overflow is the world''s largest question-and-answer community for developers, with over 23 million questions on programming, software development, and technology topics. Stack Overflow offers two API products: the public Stack Exchange API v2.3 for read/write access to Stack Overflow questions, answers, comments, users, tags, and badges; and the Stack Overflow for Teams API v3, a private team knowledge-base API with endpoints for questions, answers, articles, user groups, and SME management.'
examples:
- key_count: 4
  name: Stack Overflow Get Questions Example
  slug: stack-overflow-get-questions-example
finops:
- has_sources: false
  method: generated
  name: Stack Overflow Finops
  primary_unit: request
  service_category: API
  slug: stack-overflow-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/stack-overflow.png
json_schemas:
- name: Stack Overflow Question
  property_count: 14
  slug: stack-overflow-question
json_structures:
- name: Stack Overflow Question Structure
  property_count: 14
  slug: stack-overflow-question-structure
jsonld:
- class_count: 27
  name: Stack Overflow Context
  property_count: 4
  slug: stack-overflow-context
layout: provider
modified: '2026-05-19'
name: Stack Overflow
nav: Providers
network: true
overview: 'Stack Overflow publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Answers API, Articles API, Badges API, and 7 more. Tagged areas include Answers, Code, Developer Community, Developer Tools, and Knowledge Base.


  The Stack Overflow catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Stack Overflow''s developer surface includes authentication, engineering blog, signup flow, and 20 more developer resources.'
plans:
- name: Stack Overflow Plans Pricing
  plan_count: 3
  slug: stack-overflow-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 5
  name: Stack Overflow Rate Limits
  slug: stack-overflow-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Stack Overflow — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: stack-overflow-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 50
  extends:
  - spectral:oas
  name: Stack Overflow API Rules
  rule_count: 9
  severity_counts:
    error: 3
    hint: 0
    info: 0
    warn: 6
  slug: stack-overflow-rules
scopes:
- name: Stack Overflow Scopes
  scope_count: 3
  slug: stack-overflow-scopes
  summary_line: 3 scopes · authorizationCode
score:
  band: developing
  composite: 40.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.71
      facet: regulatory
      mean: 15.1
      score: 26.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 39.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.05
  coverage:
    artifact_dirs: 25
    catalog_earned: 57.0
    catalog_earned_first_party: 0.0
    catalog_gap: 58.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 27.3
    contract_quality: 63.5
    developer_ergonomics: 29.5
    discoverability: 60.7
    operational_transparency: 11.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 40.1
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/stack-overflow/stack-overflow-2026-06-20T194441.png
security:
- kind: authentication
  name: Stack Overflow Authentication
  slug: stack-overflow-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Stack Overflow Domain Security
  slug: stack-overflow-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: stack-overflow
tags:
- Answers
- Code
- Developer Community
- Developer Tools
- Knowledge Base
- Programming
- Q&A
- Questions
- Stack Overflow
website: https://stackoverflow.com
---
