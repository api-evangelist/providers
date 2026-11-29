---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - scopes
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: derived
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    pagination_ratio: paginated
    protected_resource_metadata: verified
    rate_limit_signal: derived
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 39.4
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 117
  human_in_the_loop: 0
  name: Eightfold AI Agentic Access
  operation_count: 221
  slug: eightfold-ai-agentic-access
  summary_line: 221 operations · 117 acting
api_count: 2
apis:
- description: Core AI platform that powers candidate matching, skills inference, career-path recommendations, and internal mobility decisions across the Eightfold suite. Customer-facing APIs are made available to e
  name: Eightfold Talent Intelligence Platform
  slug: talent-intelligence
- description: Recruiting product that surfaces candidates by skills, potential, and fit rather than resumes alone, with agentic workflows for sourcing, screening, and pipelining. Integrated with the customer ATS ov
  name: Eightfold Talent Acquisition
  slug: talent-acquisition
- description: Single view of internal talent for retention, skills development, career planning, and succession. Powers manager and employee experiences against the same Talent Intelligence model used for hiring.
  name: Eightfold Talent Management
  slug: talent-management
- description: Internal mobility marketplace that lets employees discover roles, gigs, mentors, and learning paths matched to their skills and aspirations.
  name: Eightfold Workforce Exchange
  slug: workforce-exchange
- description: Project staffing product that matches consultants and employees to billable work using AI-driven skills matching, primarily used by professional services and consulting organisations.
  name: Eightfold Resource Management
  slug: resource-management
- description: Autonomous agentic interviewer that conducts structured candidate interviews end-to-end and returns scored, skills-anchored evaluations. Embedded into customer workflows directly and via partner platf
  name: Eightfold AI Interviewer
  slug: ai-interviewer
- description: Real-time copilot for human-led interviews, providing skills-based prompts, structured note-taking, and consistent evaluation across the interview loop.
  name: Eightfold AI Interview Companion
  slug: ai-interview-companion
- description: Build-it-yourself layer that lets customers compose custom talent applications on top of the Talent Intelligence Platform without long engineering cycles.
  name: Eightfold TalentForge
  slug: talentforge
- description: Marketplace of certified partner and customer-built applications that extend the Eightfold Talent Intelligence Platform.
  name: Eightfold App Marketplace
  slug: app-marketplace
- baseURL: https://app.eightfold.ai
  baseurl_source: declared
  description: The Approval Workflow API from Eightfold AI — 1 operation(s) for approval workflow.
  name: Eightfold AI Approval Workflow API
  slug: eightfold-ai-approval-workflow-api
- baseURL: https://app.eightfold.ai
  baseurl_source: declared
  description: The Async API Status API from Eightfold AI — 1 operation(s) for async api status.
  name: Eightfold AI Async API Status API
  slug: eightfold-ai-async-api-status-api
- baseURL: https://app.eightfold.ai
  baseurl_source: declared
  description: The ATS Candidate API from Eightfold AI — 2 operation(s) for ats candidate.
  name: Eightfold AI ATS Candidate API
  slug: eightfold-ai-ats-candidate-api
- baseURL: https://app.eightfold.ai
  baseurl_source: declared
  description: The ATS Position API from Eightfold AI — 3 operation(s) for ats position.
  name: Eightfold AI ATS Position API
  slug: eightfold-ai-ats-position-api
- baseURL: https://app.eightfold.ai
  baseurl_source: declared
  description: The Booking API from Eightfold AI — 3 operation(s) for booking.
  name: Eightfold AI Booking API
  slug: eightfold-ai-booking-api
- baseURL: https://app.eightfold.ai
  baseurl_source: declared
  description: The Career Navigator API from Eightfold AI — 2 operation(s) for career navigator.
  name: Eightfold AI Career Navigator API
  slug: eightfold-ai-career-navigator-api
- baseURL: https://app.eightfold.ai
  baseurl_source: declared
  description: The Careerhub API from Eightfold AI — 5 operation(s) for careerhub.
  name: Eightfold AI Careerhub API
  slug: eightfold-ai-careerhub-api
- baseURL: https://app.eightfold.ai
  baseurl_source: declared
  description: The Comment API from Eightfold AI — 6 operation(s) for comment.
  name: Eightfold AI Comment API
  slug: eightfold-ai-comment-api
- baseURL: https://app.eightfold.ai
  baseurl_source: declared
  description: The Course API from Eightfold AI — 2 operation(s) for course.
  name: Eightfold AI Course API
  slug: eightfold-ai-course-api
- baseURL: https://app.eightfold.ai
  baseurl_source: declared
  description: The Demand API from Eightfold AI — 4 operation(s) for demand.
  name: Eightfold AI Demand API
  slug: eightfold-ai-demand-api
- baseURL: https://app.eightfold.ai
  baseurl_source: declared
  description: The Email Delivery Feedback API from Eightfold AI — 3 operation(s) for email delivery feedback.
  name: Eightfold AI Email Delivery Feedback API
  slug: eightfold-ai-email-delivery-feedback-api
- baseURL: https://app.eightfold.ai
  baseurl_source: declared
  description: The Employee API from Eightfold AI — 8 operation(s) for employee.
  name: Eightfold AI Employee API
  slug: eightfold-ai-employee-api
- baseURL: https://app.eightfold.ai
  baseurl_source: declared
  description: The Employee Role API from Eightfold AI — 2 operation(s) for employee role.
  name: Eightfold AI Employee Role API
  slug: eightfold-ai-employee-role-api
- baseURL: https://app.eightfold.ai
  baseurl_source: declared
  description: The Entity Changelog API from Eightfold AI — 1 operation(s) for entity changelog.
  name: Eightfold AI Entity Changelog API
  slug: eightfold-ai-entity-changelog-api
- baseURL: https://app.eightfold.ai
  baseurl_source: declared
  description: The Entity Profile Application API from Eightfold AI — 3 operation(s) for entity profile application.
  name: Eightfold AI Entity Profile Application API
  slug: eightfold-ai-entity-profile-application-api
- baseURL: https://app.eightfold.ai
  baseurl_source: declared
  description: The Event Candidate Activity API from Eightfold AI — 3 operation(s) for event candidate activity.
  name: Eightfold AI Event Candidate Activity API
  slug: eightfold-ai-event-candidate-activity-api
- baseURL: https://app.eightfold.ai
  baseurl_source: declared
  description: The Events API from Eightfold AI — 3 operation(s) for events.
  name: Eightfold AI Events API
  slug: eightfold-ai-events-api
- baseURL: https://app.eightfold.ai
  baseurl_source: declared
  description: The Ext AI Interview API from Eightfold AI — 3 operation(s) for ext ai interview.
  name: Eightfold AI Ext AI Interview API
  slug: eightfold-ai-ext-ai-interview-api
- baseURL: https://app.eightfold.ai
  baseurl_source: declared
  description: The Ext Booking API from Eightfold AI — 2 operation(s) for ext booking.
  name: Eightfold AI Ext Booking API
  slug: eightfold-ai-ext-booking-api
- baseURL: https://app.eightfold.ai
  baseurl_source: declared
  description: The Ext Demand API from Eightfold AI — 3 operation(s) for ext demand.
  name: Eightfold AI Ext Demand API
  slug: eightfold-ai-ext-demand-api
- baseURL: https://app.eightfold.ai
  baseurl_source: declared
  description: The Ext Demand Org Unit API from Eightfold AI — 2 operation(s) for ext demand org unit.
  name: Eightfold AI Ext Demand Org Unit API
  slug: eightfold-ai-ext-demand-org-unit-api
- baseURL: https://app.eightfold.ai
  baseurl_source: declared
  description: The Foundational Data API from Eightfold AI — 2 operation(s) for foundational data.
  name: Eightfold AI Foundational Data API
  slug: eightfold-ai-foundational-data-api
- baseURL: https://app.eightfold.ai
  baseurl_source: declared
  description: The Hiring Company API from Eightfold AI — 1 operation(s) for hiring company.
  name: Eightfold AI Hiring Company API
  slug: eightfold-ai-hiring-company-api
- baseURL: https://app.eightfold.ai
  baseurl_source: declared
  description: The Holiday API from Eightfold AI — 3 operation(s) for holiday.
  name: Eightfold AI Holiday API
  slug: eightfold-ai-holiday-api
- baseURL: https://app.eightfold.ai
  baseurl_source: declared
  description: The HRIS Employee API from Eightfold AI — 2 operation(s) for hris employee.
  name: Eightfold AI HRIS Employee API
  slug: eightfold-ai-hris-employee-api
- baseURL: https://app.eightfold.ai
  baseurl_source: declared
  description: The Insights API from Eightfold AI — 3 operation(s) for insights.
  name: Eightfold AI Insights API
  slug: eightfold-ai-insights-api
- baseURL: https://app.eightfold.ai
  baseurl_source: declared
  description: The JIE API from Eightfold AI — 3 operation(s) for jie.
  name: Eightfold AI JIE API
  slug: eightfold-ai-jie-api
- baseURL: https://app.eightfold.ai
  baseurl_source: declared
  description: The Join Talent Pool API from Eightfold AI — 1 operation(s) for join talent pool.
  name: Eightfold AI Join Talent Pool API
  slug: eightfold-ai-join-talent-pool-api
- baseURL: https://app.eightfold.ai
  baseurl_source: declared
  description: The Offer API from Eightfold AI — 3 operation(s) for offer.
  name: Eightfold AI Offer API
  slug: eightfold-ai-offer-api
- baseURL: https://app.eightfold.ai
  baseurl_source: declared
  description: The Org Unit API from Eightfold AI — 1 operation(s) for org unit.
  name: Eightfold AI Org Unit API
  slug: eightfold-ai-org-unit-api
- baseURL: https://app.eightfold.ai
  baseurl_source: declared
  description: The Performance Feedback API from Eightfold AI — 4 operation(s) for performance feedback.
  name: Eightfold AI Performance Feedback API
  slug: eightfold-ai-performance-feedback-api
- baseURL: https://app.eightfold.ai
  baseurl_source: declared
  description: The Position API from Eightfold AI — 8 operation(s) for position.
  name: Eightfold AI Position API
  slug: eightfold-ai-position-api
- baseURL: https://app.eightfold.ai
  baseurl_source: declared
  description: The Profile API from Eightfold AI — 8 operation(s) for profile.
  name: Eightfold AI Profile API
  slug: eightfold-ai-profile-api
- baseURL: https://app.eightfold.ai
  baseurl_source: declared
  description: The Profile Application API from Eightfold AI — 3 operation(s) for profile application.
  name: Eightfold AI Profile Application API
  slug: eightfold-ai-profile-application-api
- baseURL: https://app.eightfold.ai
  baseurl_source: declared
  description: The Profile Feedback API from Eightfold AI — 3 operation(s) for profile feedback.
  name: Eightfold AI Profile Feedback API
  slug: eightfold-ai-profile-feedback-api
- baseURL: https://app.eightfold.ai
  baseurl_source: declared
  description: The Profile Note API from Eightfold AI — 3 operation(s) for profile note.
  name: Eightfold AI Profile Note API
  slug: eightfold-ai-profile-note-api
- baseURL: https://app.eightfold.ai
  baseurl_source: declared
  description: The Profile Tag API from Eightfold AI — 3 operation(s) for profile tag.
  name: Eightfold AI Profile Tag API
  slug: eightfold-ai-profile-tag-api
- baseURL: https://app.eightfold.ai
  baseurl_source: declared
  description: The Question API from Eightfold AI — 2 operation(s) for question.
  name: Eightfold AI Question API
  slug: eightfold-ai-question-api
- baseURL: https://app.eightfold.ai
  baseurl_source: declared
  description: The Succession Plan API from Eightfold AI — 8 operation(s) for succession plan.
  name: Eightfold AI Succession Plan API
  slug: eightfold-ai-succession-plan-api
- baseURL: https://app.eightfold.ai
  baseurl_source: declared
  description: The Upskill Plan Assignment API from Eightfold AI — 3 operation(s) for upskill plan assignment.
  name: Eightfold AI Upskill Plan Assignment API
  slug: eightfold-ai-upskill-plan-assignment-api
- baseURL: https://app.eightfold.ai
  baseurl_source: declared
  description: The Upskill Plan Template API from Eightfold AI — 3 operation(s) for upskill plan template.
  name: Eightfold AI Upskill Plan Template API
  slug: eightfold-ai-upskill-plan-template-api
- baseURL: https://app.eightfold.ai
  baseurl_source: declared
  description: The User Calendar Event API from Eightfold AI — 3 operation(s) for user calendar event.
  name: Eightfold AI User Calendar Event API
  slug: eightfold-ai-user-calendar-event-api
- baseURL: https://app.eightfold.ai
  baseurl_source: declared
  description: The User Campaign API from Eightfold AI — 3 operation(s) for user campaign.
  name: Eightfold AI User Campaign API
  slug: eightfold-ai-user-campaign-api
- baseURL: https://app.eightfold.ai
  baseurl_source: declared
  description: The User Groups API from Eightfold AI — 4 operation(s) for user groups.
  name: Eightfold AI User Groups API
  slug: eightfold-ai-user-groups-api
- baseURL: https://app.eightfold.ai
  baseurl_source: declared
  description: The User Message API from Eightfold AI — 3 operation(s) for user message.
  name: Eightfold AI User Message API
  slug: eightfold-ai-user-message-api
- baseURL: https://app.eightfold.ai
  baseurl_source: declared
  description: The Users API from Eightfold AI — 3 operation(s) for users.
  name: Eightfold AI Users API
  slug: eightfold-ai-users-api
artifact_total: 135
common:
- group: other
  href: https://artifacts.apis.io/eightfold-ai/capabilities/eightfold-ai-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/eightfold-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/eightfold-ai/agentic-access/eightfold-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/eightfold-ai-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/eightfold-ai/rules/eightfold-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/eightfold-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/eightfold-ai/json-ld/eightfold-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/eightfold-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/eightfold-ai/vocabulary/eightfold-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/eightfold-ai-vocabulary.yml
- group: operate
  href: https://artifacts.apis.io/eightfold-ai/changelog/eightfold-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/eightfold-ai-changelog.yml
- group: other
  href: https://artifacts.apis.io/eightfold-ai/hosts/eightfold-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/eightfold-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/eightfold-ai/integrations/eightfold-ai-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/eightfold-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/eightfold-ai/vendors/eightfold-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/eightfold-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/eightfold-ai/packages/eightfold-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/eightfold-ai-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://community.eightfold.ai/site/terms
- group: company
  title: ''
  type: Newsroom
  url: https://eightfold.ai/company/press/
- group: commercial
  href: https://artifacts.apis.io/eightfold-ai/plans/eightfold-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/eightfold-ai-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/eightfold-ai/rate-limits/eightfold-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/eightfold-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/eightfold-ai/finops/eightfold-ai-finops.yml
  title: ''
  type: FinOps
  url: finops/eightfold-ai-finops.yml
- group: auth
  href: https://artifacts.apis.io/eightfold-ai/security/eightfold-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/eightfold-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/eightfold-ai/security/eightfold-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/eightfold-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://eightfold.ai
- group: other
  title: ''
  type: Products
  url: https://eightfold.ai/products/
- group: other
  title: ''
  type: Marketplace
  url: https://app.eightfold.ai/app_marketplace/
- group: operate
  title: ''
  type: Community
  url: https://community.eightfold.ai/
- group: company
  title: ''
  type: Blog
  url: https://eightfold.ai/engineering-blog/
- group: operate
  title: ''
  type: Contact
  url: https://eightfold.ai/company/contact-us/
- group: agent
  title: ''
  type: LlmsText
  url: https://eightfold.ai/llms.txt
- group: start
  title: ''
  type: DeveloperPortal
  url: https://apidocs.eightfold.ai
- group: docs
  title: ''
  type: Documentation
  url: https://apidocs.eightfold.ai/docs/getting-started
- group: docs
  title: ''
  type: APIReference
  url: https://apidocs.eightfold.ai/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://apidocs.eightfold.ai/docs/getting-started
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/EightfoldAI
- group: start
  title: ''
  type: Login
  url: https://app.eightfold.ai
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://eightfold.ai/privacy-policy/
- group: auth
  title: ''
  type: Security
  url: https://eightfold.ai/security/
- group: auth
  title: ''
  type: Compliance
  url: https://trust.eightfold.ai/
- group: operate
  title: ''
  type: ChangeLog
  url: https://apidocs.eightfold.ai/changelog/eightfold-api-release-notes
- group: agent
  href: https://artifacts.apis.io/eightfold-ai/llms/eightfold-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/eightfold-ai-llms.txt
- group: auth
  href: https://artifacts.apis.io/eightfold-ai/authentication/eightfold-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/eightfold-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/eightfold-ai/scopes/eightfold-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/eightfold-ai-scopes.yml
- group: design
  href: https://artifacts.apis.io/eightfold-ai/conventions/eightfold-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/eightfold-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/eightfold-ai/conformance/eightfold-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/eightfold-ai-conformance.yml
- group: design
  href: https://artifacts.apis.io/eightfold-ai/lifecycle/eightfold-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/eightfold-ai-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/eightfold-ai/mcp/eightfold-ai-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/eightfold-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/eightfold-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/eightfold-ai/data-model/eightfold-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/eightfold-ai-data-model.yml
- group: build
  href: https://artifacts.apis.io/eightfold-ai/packages/eightfold-ai-packages.yml
  title: ''
  type: Packages
  url: packages/eightfold-ai-packages.yml
- group: design
  href: https://artifacts.apis.io/eightfold-ai/packages/eightfold-ai-packages.yml
  title: ''
  type: Components
  url: packages/eightfold-ai-packages.yml
- group: auth
  href: https://artifacts.apis.io/eightfold-ai/security/eightfold-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/eightfold-ai-vulnerability-disclosure.yml
- group: commercial
  href: https://artifacts.apis.io/eightfold-ai/terms/eightfold-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/eightfold-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/eightfold-ai/privacy/eightfold-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/eightfold-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/eightfold-ai/compliance/eightfold-ai-compliance.yml
  title: ''
  type: Attestations
  url: compliance/eightfold-ai-compliance.yml
- group: docs
  href: https://artifacts.apis.io/eightfold-ai/ai-preferences/eightfold-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/eightfold-ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/eightfold-ai/data-license/eightfold-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/eightfold-ai-data-license.yml
created: '2026-05-23'
description: Eightfold AI is an agentic Talent Intelligence Platform that combines enterprise HR data with insights from more than a billion career profiles to power talent acquisition, talent management, workforce planning, internal mobility, resource management, and AI-driven interviewing. The platform is delivered as enterprise SaaS with sales-led onboarding; APIs and ATS/HRIS integrations are exposed to customers and certified partners (e.g. Oracle Fusion Cloud Recruiting) under contract rather than via a public, self-serve developer portal.
finops:
- has_sources: false
  method: generated
  name: Eightfold AI Finops
  primary_unit: ''
  service_category: API
  slug: eightfold-ai-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/eightfold-ai.png
json_schemas:
- name: ApprovalWorkflowSchema
  property_count: 9
  slug: eightfold-ai-approval-workflow-schema
- name: ATSPositionDataSchema
  property_count: 53
  slug: eightfold-ai-atsposition-data-schema
- name: BatchFetchEntityRequestSchema
  property_count: 1
  slug: eightfold-ai-batch-fetch-entity-request-schema
- name: BatchFetchMetaSchema
  property_count: 1
  slug: eightfold-ai-batch-fetch-meta-schema
- name: BookingSchema
  property_count: 18
  slug: eightfold-ai-booking-schema
- name: CareerNavigatorRecommendedCourseSchema
  property_count: 11
  slug: eightfold-ai-career-navigator-recommended-course-schema
- name: CareerNavigatorSearchResponseSchema
  property_count: 2
  slug: eightfold-ai-career-navigator-search-response-schema
- name: CareerPlannerRecommendedCourseSchema
  property_count: 8
  slug: eightfold-ai-career-planner-recommended-course-schema
- name: CareerPlannerRoleSchema
  property_count: 3
  slug: eightfold-ai-career-planner-role-schema
- name: CareerPlannerSkillGapSchema
  property_count: 2
  slug: eightfold-ai-career-planner-skill-gap-schema
- name: CommentBatchFetchByEntityIdsRequestSchema
  property_count: 2
  slug: eightfold-ai-comment-batch-fetch-by-entity-ids-request-schema
- name: CommentBatchFetchByExternalEntityIdsRequestSchema
  property_count: 2
  slug: eightfold-ai-comment-batch-fetch-by-external-entity-ids-request-schema
- name: CommentSchema
  property_count: 10
  slug: eightfold-ai-comment-schema
- name: CourseSchema
  property_count: 20
  slug: eightfold-ai-course-schema
- name: CreateATSProfileSchema
  property_count: 44
  slug: eightfold-ai-create-atsprofile-schema
- name: CreateOrUpdateOfferSchema
  property_count: 47
  slug: eightfold-ai-create-or-update-offer-schema
- name: DataTransactionSchema
  property_count: 1
  slug: eightfold-ai-data-transaction-schema
- name: DeleteCommentsByEntityIdResponseSchema
  property_count: 4
  slug: eightfold-ai-delete-comments-by-entity-id-response-schema
- name: DemandSchema
  property_count: 22
  slug: eightfold-ai-demand-schema
- name: EmailDeliveryFeedbackSchema
  property_count: 5
  slug: eightfold-ai-email-delivery-feedback-schema
- name: EmployeeDiversityInsightsSchema
  property_count: 2
  slug: eightfold-ai-employee-diversity-insights-schema
- name: EmployeeRoleSchema
  property_count: 16
  slug: eightfold-ai-employee-role-schema
- name: EmployeeSchema
  property_count: 76
  slug: eightfold-ai-employee-schema
- name: EntityProfileApplicationSchema
  property_count: 16
  slug: eightfold-ai-entity-profile-application-schema
- name: EventCandidateActivitySchema
  property_count: 13
  slug: eightfold-ai-event-candidate-activity-schema
- name: ExtBookingSchema
  property_count: 15
  slug: eightfold-ai-ext-booking-schema
- name: ExtDemandDataSchema
  property_count: 32
  slug: eightfold-ai-ext-demand-data-schema
- name: ExtDemandEmployeeCreateOrAdvanceApplicationStageSchema
  property_count: 8
  slug: eightfold-ai-ext-demand-employee-create-or-advance-application-stage-schema
- name: ExtDemandOrgUnitSchema
  property_count: 16
  slug: eightfold-ai-ext-demand-org-unit-schema
- name: ExternalJIERoleSchema
  property_count: 16
  slug: eightfold-ai-external-jierole-schema
- name: ExternalProfileSchema
  property_count: 65
  slug: eightfold-ai-external-profile-schema
- name: ExternalRoleSchema
  property_count: 9
  slug: eightfold-ai-external-role-schema
- name: FetchCommentsByEntityIdsResponseSchema
  property_count: 3
  slug: eightfold-ai-fetch-comments-by-entity-ids-response-schema
- name: FetchCommentsByExternalEntityIdsResponseSchema
  property_count: 4
  slug: eightfold-ai-fetch-comments-by-external-entity-ids-response-schema
- name: FoundationalDataCreateRequestSchema
  property_count: 8
  slug: eightfold-ai-foundational-data-create-request-schema
- name: FoundationalDataPatchRequestSchema
  property_count: 6
  slug: eightfold-ai-foundational-data-patch-request-schema
- name: FoundationalDataResponseSchema
  property_count: 10
  slug: eightfold-ai-foundational-data-response-schema
- name: HiringCompanySchema
  property_count: 14
  slug: eightfold-ai-hiring-company-schema
- name: HolidaySchema
  property_count: 11
  slug: eightfold-ai-holiday-schema
- name: HRISEmployeeSchema
  property_count: 63
  slug: eightfold-ai-hrisemployee-schema
- name: InsightsSchema
  property_count: 2
  slug: eightfold-ai-insights-schema
- name: JIEInsightsSchema
  property_count: 1
  slug: eightfold-ai-jieinsights-schema
- name: LocationOptionSchema
  property_count: 2
  slug: eightfold-ai-location-option-schema
- name: MatchingDemandsSchema
  property_count: 6
  slug: eightfold-ai-matching-demands-schema
- name: MetaSchema
  property_count: 3
  slug: eightfold-ai-meta-schema
- name: ModifiedEntityIdSchema
  property_count: 1
  slug: eightfold-ai-modified-entity-id-schema
- name: NoteCreateRequestSchema
  property_count: 4
  slug: eightfold-ai-note-create-request-schema
- name: Note
  property_count: 7
  slug: eightfold-ai-note
- name: OrgUnitSchema
  property_count: 16
  slug: eightfold-ai-org-unit-schema
- name: PerformanceFeedbackProvideSchema
  property_count: 4
  slug: eightfold-ai-performance-feedback-provide-schema
- name: PerformanceFeedbackRequestSchema
  property_count: 6
  slug: eightfold-ai-performance-feedback-request-schema
- name: PerformanceFeedbackSchema
  property_count: 29
  slug: eightfold-ai-performance-feedback-schema
- name: PlannedEventSchema
  property_count: 28
  slug: eightfold-ai-planned-event-schema
- name: PlannedEventsSchema
  property_count: 2
  slug: eightfold-ai-planned-events-schema
- name: ProfileApplicationSchema
  property_count: 30
  slug: eightfold-ai-profile-application-schema
- name: ProfileFeedbackSchema
  property_count: 29
  slug: eightfold-ai-profile-feedback-schema
- name: ProfileSuggestSkillSchema
  property_count: 1
  slug: eightfold-ai-profile-suggest-skill-schema
- name: QuestionTemplateSchema
  property_count: 5
  slug: eightfold-ai-question-template-schema
- name: SuccessMessageSchema
  property_count: 1
  slug: eightfold-ai-success-message-schema
- name: SuccessionPlanSchema
  property_count: 15
  slug: eightfold-ai-succession-plan-schema
- name: SuccessionPlanSuccessorSchema
  property_count: 7
  slug: eightfold-ai-succession-plan-successor-schema
- name: TagCreateRequestSchema
  property_count: 3
  slug: eightfold-ai-tag-create-request-schema
- name: Tag
  property_count: 10
  slug: eightfold-ai-tag
- name: TalentPoolSchema
  property_count: 4
  slug: eightfold-ai-talent-pool-schema
- name: TalentTraitSchema
  property_count: 8
  slug: eightfold-ai-talent-trait-schema
- name: TalentTraitsRequestSchema
  property_count: 6
  slug: eightfold-ai-talent-traits-request-schema
jsonld:
- class_count: 120
  name: Eightfold Ai Context
  property_count: 535
  slug: eightfold-ai-context
layout: provider
modified: '2026-08-08'
name: Eightfold AI
nav: Providers
network: true
overview: 'Eightfold AI publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 55 APIs, including Approval Workflow API, Async API Status API, ATS Candidate API, and 52 more. Tagged areas include Talent Intelligence, Talent Acquisition, Talent Management, AI Interviewing, and Human Resources.


  The Eightfold AI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Eightfold AI''s developer surface includes changelog, engineering blog, documentation, API reference, getting-started guide, authentication, and 45 more developer resources.'
plans:
- name: Eightfold AI Plans Pricing
  plan_count: 1
  slug: eightfold-ai-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 2
  name: Eightfold AI Rate Limits
  slug: eightfold-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 54
  extends:
  - spectral:oas
  name: Eightfold AI API Rules
  rule_count: 13
  severity_counts:
    error: 8
    hint: 0
    info: 1
    warn: 4
  slug: eightfold-ai-rules
scopes:
- name: Eightfold AI Scopes
  scope_count: 0
  slug: eightfold-ai-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: exemplar
  composite: 67.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.95
      facet: regulatory
      mean: 18.8
      score: 45.1
      weight: 0.15
    - against: peer mean
      contribution: 5.4
      facet: upsert
      mean: 7.06
      score: 61.1
      weight: 0.1
    base: 58.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 67.41
  coverage:
    artifact_dirs: 40
    catalog_earned: 66.8
    catalog_earned_first_party: 0.0
    catalog_gap: 48.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 65.6
    developer_ergonomics: 66.1
    discoverability: 75.0
    operational_transparency: 33.3
  previous_composite: 67.4
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 46
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 45.1
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 61.1
screenshot: https://apis.io/screenshots/eightfold-ai/eightfold-ai-2026-07-25T213004.png
security:
- kind: authentication
  name: Eightfold AI Authentication
  slug: eightfold-ai-authentication
  summary_line: oauth2/http · 2 schemes
- kind: domain-security
  name: Eightfold AI Domain Security
  slug: eightfold-ai-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Eightfold AI Vulnerability Disclosure
  slug: eightfold-ai-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: Eightfold AI Trust Center
  slug: eightfold-ai-trust-center
  summary_line: SOC 2, ISO 27001, ISO 27017
skill_count: 3
skills:
- name: Find internal mobility matches for an employee
  slug: eightfold-ai-employee-internal-mobility
- name: Match candidates to an open position
  slug: eightfold-ai-match-candidates-to-position
- name: Create a candidate profile and advance their application stage
  slug: eightfold-ai-source-and-advance-candidate
slug: eightfold-ai
tags:
- Talent Intelligence
- Talent Acquisition
- Talent Management
- AI Interviewing
- Human Resources
- Workforce Planning
- AI Agents
website: https://eightfold.ai
---
