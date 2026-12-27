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
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
- acting_count: 14
  human_in_the_loop: 0
  name: Workleap Agentic Access
  operation_count: 29
  slug: workleap-agentic-access
  summary_line: 29 operations · 14 acting
api_count: 1
apis:
- baseURL: https://api.workleap.com
  baseurl_source: declared
  description: User and system attribute management
  name: Workleap Attributes API
  phrasing_intents:
  - id: getAttributeDefinitions
    intent: List organization system attributes
    question: What system attributes are defined for my organization?
  - id: getUserAttributes
    intent: Get a user's system attributes
    question: What system attributes are set on a specific user?
  - id: modifyUserAttributes
    intent: Update a user's system attributes
    question: How do I change a user's system attributes?
  phrasing_ops: 3
  slug: workleap-attributes-api
- baseURL: https://api.workleap.com
  baseurl_source: declared
  description: Engagement scores and metrics for teams and organizations
  name: Workleap Engagement API
  phrasing_intents:
  - id: getAllEngagementScores
    intent: Get engagement scores for all teams
    question: What is the engagement score for each team?
  - id: getEngagementMetrics
    intent: Get organization engagement metrics
    question: What are the overall engagement metrics for the organization?
  - id: getEngagementScores
    intent: Get organization engagement scores
    question: What is the organization's overall engagement score?
  phrasing_ops: 3
  slug: workleap-engagement-api
- baseURL: https://api.workleap.com
  baseurl_source: declared
  description: Feedback retrieval and management
  name: Workleap Feedback API
  phrasing_intents:
  - id: getFeedbackById
    intent: Get one piece of feedback
    question: How do I read a single piece of feedback by its ID?
  - id: getFeedbacksLabels
    intent: List custom feedback labels
    question: What custom labels are used on feedback in my organization?
  - id: searchFeedbacks
    intent: Search feedback by team, tone or date
    question: How do I find feedback from one team with a negative tone?
  phrasing_ops: 3
  slug: workleap-feedback-api
- baseURL: https://api.workleap.com
  baseurl_source: declared
  description: GoodVibes recognition items and collections
  name: Workleap GoodVibes API
  phrasing_intents:
  - id: getGoodVibe
    intent: Get one recognition GoodVibe
    question: How do I look up a single GoodVibe by its ID?
  - id: getGoodVibes
    intent: List recognition GoodVibes
    question: How do I list recognition GoodVibes for a team?
  - id: getGoodVibesCollections
    intent: List GoodVibes collections
    question: What GoodVibes collections are available?
  phrasing_ops: 3
  slug: workleap-goodvibes-api
- baseURL: https://api.workleap.com
  baseurl_source: declared
  description: Group management within an organization
  name: Workleap Groups API
  phrasing_intents:
  - id: createGroup
    intent: Create a group
    question: How do I create a new group for a team?
  - id: searchGroups
    intent: Search groups
    question: Which groups exist in our organization?
  - id: getGroup
    intent: Get a group
    question: What are the details of one group?
  - id: updateGroup
    intent: Update a group
    question: How do I rename an existing group?
  - id: deleteGroup
    intent: Delete a group
    question: How do I delete a group?
  - id: modifyGroupMembership
    intent: Add or remove users from a group
    question: How do I add users to a group?
  phrasing_ops: 6
  slug: workleap-groups-api
- baseURL: https://api.workleap.com
  baseurl_source: declared
  description: CSV and JSON-based provisioning workflows
  name: Workleap Provisioning API
  phrasing_intents:
  - id: processCsvProvisioning
    intent: Schedule a CSV provisioning
    question: How do I bulk provision users from a CSV file?
  - id: processJsonProvisioning
    intent: Schedule a JSON provisioning
    question: Can I provision users with a JSON payload?
  phrasing_ops: 2
  slug: workleap-provisioning-api
- baseURL: https://api.workleap.com
  baseurl_source: declared
  description: User management and provisioning
  name: Workleap Users API
  phrasing_intents:
  - id: activateUsers
    intent: Activate users
    question: How do I make deactivated users active again?
  - id: createUser
    intent: Create a user
    question: How do I add a new employee to Workleap?
  - id: deactivateUsers
    intent: Deactivate users
    question: How do I deactivate users who have left the company?
  - id: getUser
    intent: Get a user
    question: What job title and department does a specific user have?
  - id: updateUser
    intent: Update a user
    question: How do I change an employee's job title or department?
  - id: deleteUser
    intent: Delete a user
    question: How do I remove a terminated employee from Workleap?
  - id: searchUsers
    intent: Search users
    question: How do I find users by name or email?
  - id: updateUserAvatar
    intent: Upload a user's avatar
    question: How do I upload a profile photo for a user?
  phrasing_ops: 9
  slug: workleap-users-api
artifact_total: 56
collections:
- collection_type: open
  name: Workleap Attributes API
  slug: open-workleap-attributes-api
- collection_type: open
  name: Workleap Attributes Engagement API
  slug: open-workleap-engagement-api
- collection_type: open
  name: Workleap Attributes Feedback API
  slug: open-workleap-feedback-api
- collection_type: open
  name: Workleap Attributes GoodVibes API
  slug: open-workleap-goodvibes-api
- collection_type: open
  name: Workleap Attributes Groups API
  slug: open-workleap-groups-api
- collection_type: open
  name: Workleap Attributes Provisioning API
  slug: open-workleap-provisioning-api
- collection_type: open
  name: Workleap Attributes Users API
  slug: open-workleap-users-api
common:
- group: design
  href: https://artifacts.apis.io/workleap/rules/workleap-wl-api-guidelines-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/workleap-wl-api-guidelines-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/workleap/rules/workleap-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/workleap-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/workleap/json-ld/workleap-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/workleap-context.jsonld
- group: agent
  href: https://artifacts.apis.io/workleap/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/workleap/data-model/workleap-data-model.yml
  title: ''
  type: DataModel
  url: data-model/workleap-data-model.yml
- group: operate
  href: https://artifacts.apis.io/workleap/changelog/workleap-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/workleap-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://security.workleap.com/
- group: design
  href: https://artifacts.apis.io/workleap/errors/workleap-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/workleap-problem-types.yml
- group: design
  href: https://artifacts.apis.io/workleap/conformance/workleap-conformance.yml
  title: ''
  type: Conformance
  url: conformance/workleap-conformance.yml
- group: agent
  href: https://artifacts.apis.io/workleap/llms/workleap-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/workleap-llms.txt
- group: auth
  href: https://artifacts.apis.io/workleap/well-known/workleap-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/workleap-help-security.txt
- group: agent
  href: https://artifacts.apis.io/workleap/well-known/workleap-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/workleap-well-known.yml
- group: other
  href: https://artifacts.apis.io/workleap/hosts/workleap-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/workleap-hosts.yml
- group: build
  href: https://artifacts.apis.io/workleap/integrations/workleap-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/workleap-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/workleap/vendors/workleap-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/workleap-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://workleap.com/trust-center/terms
- group: operate
  title: ''
  type: Support
  url: https://help.workleap.com/en/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://workleap.com/trust-center/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://workleap.com/media
- group: other
  href: https://artifacts.apis.io/workleap/capabilities/workleap-capability-edges.yml
  title: Workleap Business Capability Map
  type: X-CapabilityMap
  url: capabilities/workleap-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/workleap/agentic-access/workleap-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/workleap-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/workleap/security/workleap-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/workleap-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/workleap/security/workleap-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/workleap-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/workleap/authentication/workleap-authentication.yml
  title: ''
  type: Authentication
  url: authentication/workleap-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://workleap.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.api.workleap.com/docs/getting-started
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/workleap
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/workleaphq
- group: company
  title: ''
  type: Blog
  url: https://workleap.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://workleap.com/pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://status.workleap.com/
- group: other
  title: ''
  type: X
  url: https://x.com/workleaphq
- group: commercial
  href: https://artifacts.apis.io/workleap/plans/workleap-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/workleap-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/workleap/rate-limits/workleap-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/workleap-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/workleap/finops/workleap-finops.yml
  title: ''
  type: FinOps
  url: finops/workleap-finops.yml
- group: design
  href: https://artifacts.apis.io/workleap/vocabulary/workleap-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/workleap-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/workleap/json-ld/workleap-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/workleap-context.jsonld
- group: docs
  href: https://artifacts.apis.io/workleap/json-schema/workleap-user.json
  title: ''
  type: JSONSchema
  url: json-schema/workleap-user.json
- group: docs
  href: https://artifacts.apis.io/workleap/json-schema/workleap-group.json
  title: ''
  type: JSONSchema
  url: json-schema/workleap-group.json
- group: docs
  href: https://artifacts.apis.io/workleap/json-schema/workleap-feedback.json
  title: ''
  type: JSONSchema
  url: json-schema/workleap-feedback.json
- group: design
  title: ''
  type: SpectralRules
  url: https://github.com/workleap/wl-api-guidelines/blob/764bd20880f60765a48197b7ee0afca9bc0bd2bd/.workleap.rules.yaml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.api.workleap.com
created: '2026-06-13'
description: Workleap is an employee experience platform (formerly GSoft/Officevibe) that provides a suite of products covering engagement surveys, performance management, recognition, onboarding, and learning management. The Workleap REST API allows developers and HR teams to automate user provisioning, group management, and organization-wide sync operations with their HRIS. The API also exposes engagement scores, pulse survey results, feedback data, GoodVibes recognition items, and team sentiment analytics collected by the Officevibe product. Authentication uses an API key passed via the workleap-subscription-key header, and API access is available on the Pro and Enterprise subscription plans.
examples:
- key_count: 5
  name: Workleap Create User Example
  slug: workleap-create-user-example
- key_count: 5
  name: Workleap Search Feedback Example
  slug: workleap-search-feedback-example
finops:
- has_sources: true
  method: derived
  name: Workleap Finops
  primary_unit: plan + per manager/month
  service_category: ''
  slug: workleap-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/workleap.png
json_schemas:
- name: AttributeDefinition
  property_count: 4
  slug: workleap-attribute-definition
- name: CreateGroupRequest
  property_count: 2
  slug: workleap-create-group-request
- name: CreateUserRequest
  property_count: 6
  slug: workleap-create-user-request
- name: EngagementMetric
  property_count: 4
  slug: workleap-engagement-metric
- name: FeedbackLabel
  property_count: 3
  slug: workleap-feedback-label
- name: Feedback
  property_count: 8
  slug: workleap-feedback
- name: FeedbackSearchRequest
  property_count: 8
  slug: workleap-feedback-search-request
- name: Workleap Feedback
  property_count: 8
  slug: workleap-feedback
- name: GoodVibeCollection
  property_count: 4
  slug: workleap-good-vibe-collection
- name: GoodVibe
  property_count: 6
  slug: workleap-good-vibe
- name: GroupMembershipRequest
  property_count: 2
  slug: workleap-group-membership-request
- name: Group
  property_count: 6
  slug: workleap-group
- name: GroupSearchRequest
  property_count: 3
  slug: workleap-group-search-request
- name: Workleap Group
  property_count: 6
  slug: workleap-group
- name: JsonProvisioningRequest
  property_count: 2
  slug: workleap-json-provisioning-request
- name: OrganizationEngagementScores
  property_count: 3
  slug: workleap-organization-engagement-scores
- name: ProvisioningResponse
  property_count: 3
  slug: workleap-provisioning-response
- name: TeamEngagementScore
  property_count: 5
  slug: workleap-team-engagement-score
- name: UpdateGroupRequest
  property_count: 2
  slug: workleap-update-group-request
- name: UpdateUserRequest
  property_count: 5
  slug: workleap-update-user-request
- name: UserAttributePatch
  property_count: 2
  slug: workleap-user-attribute-patch
- name: UserAttribute
  property_count: 3
  slug: workleap-user-attribute
- name: User
  property_count: 10
  slug: workleap-user
- name: UserSearchRequest
  property_count: 4
  slug: workleap-user-search-request
- name: UserStateChangeRequest
  property_count: 1
  slug: workleap-user-state-change-request
- name: UserStateChangeResponse
  property_count: 2
  slug: workleap-user-state-change-response
- name: Workleap User
  property_count: 10
  slug: workleap-user
jsonld:
- class_count: 11
  name: Workleap Context
  property_count: 52
  slug: workleap-context
layout: provider
modified: '2026-06-13'
name: Workleap
nav: Providers
network: true
overview: 'Workleap publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Attributes API, Engagement API, Feedback API, and 4 more. Tagged areas include Employee Experience, Human Resources, Engagement, Pulse Surveys, and Performance Management.


  The Workleap catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Workleap''s developer surface includes changelog, support, authentication, documentation, engineering blog, pricing, and 36 more developer resources.'
plans:
- name: Workleap Plans Pricing
  plan_count: 3
  slug: workleap-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 1
  name: Workleap Rate Limits
  slug: workleap-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Workleap — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: workleap-jsonschema-spectral-rules
- authorship: provider
  effective_rule_count: 60
  extends:
  - spectral:oas
  name: Workleap — wl api guidelines rules
  rule_count: 19
  severity_counts:
    error: 2
    hint: 0
    info: 0
    warn: 17
  slug: workleap-wl-api-guidelines-spectral-rules
score:
  band: strong
  composite: 65.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.68
      facet: regulatory
      mean: 18.8
      score: 30.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 64.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 65.05
  coverage:
    artifact_dirs: 38
    catalog_earned: 96.5
    catalog_earned_first_party: 30.0
    catalog_gap: 18.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 17.6
  facets:
    access_clarity: 70.2
    contract_governance: 72.7
    contract_quality: 72.5
    developer_ergonomics: 39.0
    discoverability: 85.7
    operational_transparency: 52.4
  previous_composite: 47.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 30.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/workleap/workleap-2026-06-20T201612.png
security:
- kind: authentication
  name: Workleap Authentication
  slug: workleap-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Workleap Domain Security
  slug: workleap-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Workleap Trust Center
  slug: workleap-trust-center
  summary_line: SOC 2, GDPR
skill_count: 3
skills:
- name: workleap-create-and-retrieve-user
  slug: workleap-create-and-retrieve-user
  url: https://artifacts.apis.io/workleap/skills/workleap-create-and-retrieve-user.md
- name: workleap-feedback-retrieve-and-search
  slug: workleap-feedback-retrieve-and-search
  url: https://artifacts.apis.io/workleap/skills/workleap-feedback-retrieve-and-search.md
- name: workleap-groups-create-and-manage
  slug: workleap-groups-create-and-manage
  url: https://artifacts.apis.io/workleap/skills/workleap-groups-create-and-manage.md
slug: workleap
tags:
- Employee Experience
- Human Resources
- Engagement
- Pulse Surveys
- Performance Management
- Officevibe
- User Provisioning
- HRIS
- Recognition
- Onboarding
website: https://workleap.com
---
