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
    agent_skills: partial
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
    openapi_examples: documented
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    oss_license_coverage: most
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
  score: 26.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: Treblle Agentic Access
  operation_count: 12
  slug: treblle-agentic-access
  summary_line: 12 operations · 5 acting
api_count: 1
apis:
- description: Treblle analyzes 40 API-specific data points for every API request. All data is consolidated and easily accessible in one centralized location. The only platform you need to build, ship and understand
  name: Treblle
  slug: treblle
- description: Treblle API Intelligence is a federated platform that provides 50+ API-specific data points for every request across an entire API landscape, helping teams debug and deploy fixes 15x faster through en
  name: Treblle API Intelligence
  slug: api-intelligence
- description: 'Treblle API Documentation automatically generates real-time API documentation from live API traffic and SDK instrumentation, including authentication methods, endpoints, OpenAPI specs, Swagger editor '
  name: Treblle API Documentation
  slug: api-documentation
- description: Treblle API Governance runs 30+ automated tests on APIs to assess design, performance, and security with API scoring systems. It enables shift-left and runtime security governance through automated ru
  name: Treblle API Governance
  slug: api-governance
- description: Treblle API Analytics provides customizable dashboards for monitoring API performance and usage, enabling teams to track request metrics, location data, device information, and response times with rea
  name: Treblle API Analytics
  slug: api-analytics
- description: Treblle API Security provides real-time threat detection with 15+ automated security checks on every API request, analyzing payloads for SQL injection patterns, performing IP reputation checks, detect
  name: Treblle API Security
  slug: api-security
- description: Treblle API Insights is a free governance tool that evaluates OpenAPI specifications, providing scores from 1-100 and letter grades from A-F across design, security, and performance categories with 30
  name: Treblle API Insights
  slug: api-insights
- description: Alfred is Treblle's AI-powered integration assistant for developer portals, enabling automated code generation across multiple programming languages, endpoint discovery, and intelligent API documentat
  name: Treblle Alfred AI
  slug: alfred
- description: Aspen is Treblle's intelligent API testing application for macOS featuring AI-powered capabilities through Alfred AI, the ability to organize API requests through Collections, automatic code generatio
  name: Treblle Aspen API Testing
  slug: aspen
- baseURL: https://app.treblle.com/api/v1
  baseurl_source: declared
  description: Retrieve performance metrics, usage statistics, error rates, and geographic distribution data for monitored APIs.
  name: Treblle Analytics API
  phrasing_intents:
  - id: getProjectAnalytics
    intent: Get aggregated analytics for a project
    question: What is the error rate and average response time for my project?
  phrasing_ops: 1
  slug: treblle-analytics-api
- baseURL: https://app.treblle.com/api/v1
  baseurl_source: declared
  description: View auto-discovered endpoints detected by Treblle from live traffic, including documentation and schema data.
  name: Treblle Endpoints API
  phrasing_intents:
  - id: listEndpoints
    intent: List endpoints discovered in a project
    question: Which endpoints has Treblle auto-discovered from my API traffic?
  phrasing_ops: 1
  slug: treblle-endpoints-api
- baseURL: https://app.treblle.com/api/v1
  baseurl_source: declared
  description: Run automated API governance checks against OpenAPI specifications, scoring APIs on design, security, and performance dimensions.
  name: Treblle Governance API
  phrasing_intents:
  - id: runGovernanceCheck
    intent: Score an OpenAPI spec against governance rules
    question: How do I check an OpenAPI spec against Treblle's governance rules?
  phrasing_ops: 1
  slug: treblle-governance-api
- baseURL: https://app.treblle.com/api/v1
  baseurl_source: declared
  description: Manage project team members and access permissions.
  name: Treblle Members API
  phrasing_intents:
  - id: listMembers
    intent: List members of a project
    question: Who has access to my project?
  - id: inviteMember
    intent: Invite a member to a project
    question: How do I add a teammate to a project?
  phrasing_ops: 2
  slug: treblle-members-api
- baseURL: https://app.treblle.com/api/v1
  baseurl_source: declared
  description: Create and manage Treblle API projects. Each project corresponds to a monitored API and generates an API ID and SDK token.
  name: Treblle Projects API
  phrasing_intents:
  - id: listProjects
    intent: List API projects in the workspace
    question: Which API projects are monitored in my Treblle workspace?
  - id: createProject
    intent: Create an API project
    question: How do I start monitoring a new API in Treblle?
  - id: getProject
    intent: Get an API project's details
    question: What configuration and monitoring stats does one project have?
  - id: updateProject
    intent: Update an API project's configuration
    question: Can I rename an existing API project or change its environment?
  - id: deleteProject
    intent: Delete an API project
    question: How do I delete a project and its data?
  phrasing_ops: 5
  slug: treblle-projects-api
- baseURL: https://app.treblle.com/api/v1
  baseurl_source: declared
  description: Access real-time API request and response logs captured by Treblle SDK instrumentation across all monitored APIs.
  name: Treblle Requests API
  phrasing_intents:
  - id: listRequests
    intent: List API requests captured for a project
    question: Which requests did my API capture in a date range?
  - id: getRequest
    intent: Get a captured API request
    question: What headers, body and response did one captured request include?
  phrasing_ops: 2
  slug: treblle-requests-api
arazzos:
- description: List workspace projects, select the first one, and retrieve its analytics over a date range.
  name: Treblle Find a Project and Pull Its Analytics
  slug: treblle-find-project-and-analytics-workflow
- description: Resolve a project then run Treblle's governance check against an OpenAPI spec and capture the scorecard.
  name: Treblle Governance Scorecard
  slug: treblle-governance-scorecard-workflow
- description: Create a project, invite a teammate to it, and list the resulting member roster.
  name: Treblle Onboard a Project and Its Team
  slug: treblle-onboard-project-and-team-workflow
- description: Resolve a project then pull its analytics and auto-discovered endpoints for a single health view.
  name: Treblle Project Health Snapshot
  slug: treblle-project-health-snapshot-workflow
- description: Resolve a project, list its captured API requests, and pull the full detail of the most recent one.
  name: Treblle Inspect a Project's Recent Requests
  slug: treblle-project-recent-requests-workflow
- description: Create a Treblle project and confirm its API ID and SDK token are ready for instrumentation.
  name: Treblle Provision a Monitoring Project
  slug: treblle-provision-project-workflow
- description: Find requests returning a given error status code for a project and open the most recent failure's detail.
  name: Treblle Triage Failing API Requests
  slug: treblle-triage-error-requests-workflow
- description: Read a project, update its environment and metadata, and confirm the change took effect.
  name: Treblle Promote a Project's Environment
  slug: treblle-update-project-environment-workflow
artifact_total: 62
collections:
- collection_type: postman
  name: Treblle API
  slug: postman-treblle-api
- collection_type: open
  name: Treblle Analytics API
  slug: open-treblle-analytics-api
- collection_type: open
  name: Treblle API
  slug: open-treblle-api
- collection_type: open
  name: Treblle Analytics Endpoints API
  slug: open-treblle-endpoints-api
- collection_type: open
  name: Treblle Analytics Governance API
  slug: open-treblle-governance-api
- collection_type: open
  name: Treblle Analytics Members API
  slug: open-treblle-members-api
- collection_type: open
  name: Treblle Analytics Projects API
  slug: open-treblle-projects-api
- collection_type: open
  name: Treblle Analytics Requests API
  slug: open-treblle-requests-api
common:
- group: other
  href: https://artifacts.apis.io/treblle/capabilities/treblle-capability-edges.yml
  title: Treblle Business Capability Map
  type: CapabilityMap
  url: capabilities/treblle-capability-edges.yml
- group: operate
  href: https://artifacts.apis.io/treblle/changelog/treblle-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/treblle-changelog.yml
- group: commercial
  href: https://artifacts.apis.io/treblle/finops/treblle-finops.yml
  title: ''
  type: FinOps
  url: finops/treblle-finops.yml
- group: operate
  href: https://artifacts.apis.io/treblle/rate-limits/treblle-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/treblle-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/treblle/plans/treblle-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/treblle-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/treblle/rules/treblle-rules.yml
  title: ''
  type: Spectral
  url: rules/treblle-rules.yml
- group: design
  href: https://artifacts.apis.io/treblle/rules/treblle-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/treblle-jsonschema-spectral-rules.yml
- group: agent
  href: https://artifacts.apis.io/treblle/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/treblle/data-model/treblle-data-model.yml
  title: ''
  type: DataModel
  url: data-model/treblle-data-model.yml
- group: design
  href: https://artifacts.apis.io/treblle/conventions/treblle-conventions.yml
  title: ''
  type: Conventions
  url: conventions/treblle-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://treblle.com/security-compliance
- group: design
  href: https://artifacts.apis.io/treblle/errors/treblle-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/treblle-problem-types.yml
- group: design
  href: https://artifacts.apis.io/treblle/conformance/treblle-conformance.yml
  title: ''
  type: Conformance
  url: conformance/treblle-conformance.yml
- group: other
  href: https://artifacts.apis.io/treblle/hosts/treblle-hosts.yml
  title: ''
  type: Hosts
  url: hosts/treblle-hosts.yml
- group: other
  href: https://artifacts.apis.io/treblle/vendors/treblle-vendors.yml
  title: ''
  type: Vendors
  url: vendors/treblle-vendors.yml
- group: build
  href: https://artifacts.apis.io/treblle/packages/treblle-packages.yml
  title: ''
  type: SDKs
  url: packages/treblle-packages.yml
- group: build
  href: https://artifacts.apis.io/treblle/packages/treblle-packages.yml
  title: ''
  type: Packages
  url: packages/treblle-packages.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://treblle.com/release-notes
- group: company
  title: ''
  type: Website
  url: https://www.treblle.com/
- group: agent
  href: https://artifacts.apis.io/treblle/agentic-access/treblle-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/treblle-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/treblle/security/treblle-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/treblle-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/treblle/security/treblle-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/treblle-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/treblle/authentication/treblle-authentication.yml
  title: ''
  type: Authentication
  url: authentication/treblle-authentication.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/treblle/overview
- group: design
  href: https://artifacts.apis.io/treblle/arazzo/treblle-find-project-and-analytics-workflow.yml
  title: Treblle Find a Project and Pull Its Analytics
  type: Arazzo
  url: arazzo/treblle-find-project-and-analytics-workflow.yml
- group: design
  href: https://artifacts.apis.io/treblle/arazzo/treblle-governance-scorecard-workflow.yml
  title: Treblle Governance Scorecard
  type: Arazzo
  url: arazzo/treblle-governance-scorecard-workflow.yml
- group: design
  href: https://artifacts.apis.io/treblle/arazzo/treblle-onboard-project-and-team-workflow.yml
  title: Treblle Onboard a Project and Its Team
  type: Arazzo
  url: arazzo/treblle-onboard-project-and-team-workflow.yml
- group: design
  href: https://artifacts.apis.io/treblle/arazzo/treblle-project-health-snapshot-workflow.yml
  title: Treblle Project Health Snapshot
  type: Arazzo
  url: arazzo/treblle-project-health-snapshot-workflow.yml
- group: design
  href: https://artifacts.apis.io/treblle/arazzo/treblle-project-recent-requests-workflow.yml
  title: Treblle Inspect a Project's Recent Requests
  type: Arazzo
  url: arazzo/treblle-project-recent-requests-workflow.yml
- group: design
  href: https://artifacts.apis.io/treblle/arazzo/treblle-provision-project-workflow.yml
  title: Treblle Provision a Monitoring Project
  type: Arazzo
  url: arazzo/treblle-provision-project-workflow.yml
- group: design
  href: https://artifacts.apis.io/treblle/arazzo/treblle-triage-error-requests-workflow.yml
  title: Treblle Triage Failing API Requests
  type: Arazzo
  url: arazzo/treblle-triage-error-requests-workflow.yml
- group: design
  href: https://artifacts.apis.io/treblle/arazzo/treblle-update-project-environment-workflow.yml
  title: Treblle Promote a Project's Environment
  type: Arazzo
  url: arazzo/treblle-update-project-environment-workflow.yml
- group: commercial
  title: Pricing - Treblle
  type: Pricing
  url: https://treblle.com/pricing
- group: docs
  title: Getting Started with Treblle
  type: Documentation
  url: https://docs.treblle.com/guides/getting-started/
- group: build
  title: Integrations - Treblle
  type: Integrations
  url: https://docs.treblle.com/integrations/
- group: start
  title: Getting Started with Treblle
  type: GettingStarted
  url: https://docs.treblle.com/guides/getting-started/
- group: other
  title: Customers - Treblle
  type: Customers
  url: https://treblle.com/customers
- group: operate
  title: Treblle Status Page
  type: StatusPage
  url: https://status.treblle.com/
- group: company
  title: Treblle Blog
  type: Blog
  url: https://blog.treblle.com/
- group: auth
  title: Data Security - Treblle
  type: Security
  url: https://treblle.com/security
- group: commercial
  title: Terms of Service - Treblle
  type: TermsOfService
  url: https://treblle.com/terms-of-service
- group: commercial
  title: Privacy Policy - Treblle
  type: PrivacyPolicy
  url: https://treblle.com/privacy-policy
- group: operate
  title: Support - Treblle
  type: Support
  url: https://treblle.com/contact
- group: company
  title: About Us - Treblle
  type: About
  url: https://treblle.com/about-us
- group: other
  title: Treblle Enterprise Platform
  type: Enterprise
  url: https://treblle.com/enterprise
- group: build
  title: Treblle GitHub Organization
  type: GitHubOrg
  url: https://github.com/treblle
- group: company
  title: Treblle on LinkedIn
  type: LinkedIn
  url: https://www.linkedin.com/company/treblle
- group: company
  title: Treblle on Twitter
  type: Twitter
  url: https://twitter.com/treblleapi
- group: start
  title: Treblle Sign Up
  type: Signup
  url: https://identity.treblle.com/register
- group: start
  title: Treblle Login
  type: Login
  url: https://identity.treblle.com/login
- group: design
  href: https://artifacts.apis.io/treblle/vocabulary/treblle-vocabulary.yml
  title: Treblle Vocabulary
  type: Vocabulary
  url: vocabulary/treblle-vocabulary.yml
- group: commercial
  href: https://artifacts.apis.io/treblle/terms/treblle-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/treblle-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/treblle/privacy/treblle-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/treblle-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/treblle/eligibility/treblle-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/treblle-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/treblle/ai-preferences/treblle-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/treblle-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/treblle/data-license/treblle-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/treblle-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/treblle/treblle-mcp-plugin
coverage:
  checked: '2026-10-04'
  detail: Documentation at docs.treblle.com is rendered via Nextra and provides no machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://docs.treblle.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2025-01-08'
description: Treblle helps engineering and product teams build, ship and understand their REST APIs in one single place. Empowering API producers by showing actionable data in real-time where it matters. Gain a deeper understanding of your API consumers and elevate developer experience (DX). Treblle analyzes 40+ API-specific data points for every API request across the entire API landscape.
examples:
- key_count: 2
  name: Treblle List Projects Example
  slug: treblle-list-projects-example
- key_count: 2
  name: Treblle Run Governance Example
  slug: treblle-run-governance-example
finops:
- has_sources: true
  method: derived
  name: Treblle Finops
  primary_unit: subscription
  service_category: ''
  slug: treblle-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/treblle.png
json_schemas:
- name: ApiRequest
  property_count: 8
  slug: treblle-apirequest
- name: ApiRequestDetail
  property_count: 12
  slug: treblle-apirequestdetail
- name: CreateProjectRequest
  property_count: 3
  slug: treblle-createprojectrequest
- name: Endpoint
  property_count: 7
  slug: treblle-endpoint
- name: Treblle Governance Result
  property_count: 9
  slug: treblle-governance
- name: GovernanceCheckRequest
  property_count: 1
  slug: treblle-governancecheckrequest
- name: GovernanceResult
  property_count: 9
  slug: treblle-governanceresult
- name: InviteMemberRequest
  property_count: 2
  slug: treblle-invitememberrequest
- name: Member
  property_count: 5
  slug: treblle-member
- name: PaginationMeta
  property_count: 4
  slug: treblle-paginationmeta
- name: Treblle Project
  property_count: 9
  slug: treblle-project
- name: ProjectAnalytics
  property_count: 6
  slug: treblle-projectanalytics
- name: Treblle API Request
  property_count: 13
  slug: treblle-request
- name: UpdateProjectRequest
  property_count: 3
  slug: treblle-updateprojectrequest
json_structures:
- name: Treblle Project Structure
  property_count: 0
  slug: treblle-project-structure
- name: Treblle Structure
  property_count: 0
  slug: treblle-structure
jsonld:
- class_count: 32
  name: Treblle Context
  property_count: 0
  slug: treblle-context
layout: provider
modified: '2026-05-19'
name: Treblle
nav: Providers
network: true
overview: 'Treblle publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 15 APIs, including Analytics API, Endpoints API, Governance API, and 12 more. Tagged areas include Analytics, Artificial Intelligence, Developer Experience, Documentation, and Governance.


  The Treblle catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Treblle''s developer surface includes changelog, authentication, pricing, documentation, getting-started guide, engineering blog, support, and 50 more developer resources.'
plans:
- name: Treblle Plans Pricing
  plan_count: 3
  slug: treblle-plans-pricing
- name: Treblle Price Estimates
  plan_count: 0
  slug: treblle-price-estimates
random_paper: 26
rate_limits:
- limit_count: 3
  name: Treblle Rate Limits
  slug: treblle-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Treblle — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: treblle-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 48
  extends:
  - spectral:oas
  name: Treblle API Rules
  rule_count: 7
  severity_counts:
    error: 2
    hint: 0
    info: 0
    warn: 5
  slug: treblle-rules
score:
  band: exemplar
  composite: 69.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.09
      facet: regulatory
      mean: 15.1
      score: 29.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 68.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 69.4
  coverage:
    artifact_dirs: 46
    catalog_earned: 76.0
    catalog_earned_first_party: 12.0
    catalog_gap: 39.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 95.7
    contract_governance: 45.5
    contract_quality: 77.9
    developer_ergonomics: 58.7
    discoverability: 57.1
    operational_transparency: 50.0
  previous_composite: 69.4
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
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
      standard: hipaa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/treblle/treblle-2026-06-20T195643.png
security:
- kind: authentication
  name: Treblle Authentication
  slug: treblle-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Treblle Domain Security
  slug: treblle-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Treblle Trust Center
  slug: treblle-trust-center
  summary_line: SOC 2, ISO 27001, PCI DSS, HIPAA, GDPR
skill_count: 2
skills:
- name: treblle-create-and-get-project
  slug: treblle-create-and-get-project
  url: https://artifacts.apis.io/treblle/skills/treblle-create-and-get-project.md
- name: treblle-list-and-invite-members
  slug: treblle-list-and-invite-members
  url: https://artifacts.apis.io/treblle/skills/treblle-list-and-invite-members.md
slug: treblle
tags:
- Analytics
- Artificial Intelligence
- Developer Experience
- Documentation
- Governance
- Insights
- Observability
- Platform
- Security
- Testing
- API Analytics
- API Documentation
- API Governance
- API Observability
- API Security
website: https://www.treblle.com/
---
