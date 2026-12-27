---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - '{''url'': ''https://cloudacademy.com'', ''status'': 301, ''note'': ''declared website redirects to https://platform.qa.com/login/ — a different registrable domain (cloudacademy.com -> qa.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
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
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 29.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 36
  human_in_the_loop: 0
  name: Cloud Academy Agentic Access
  operation_count: 52
  slug: cloud-academy-agentic-access
  summary_line: 52 operations · 36 acting
api_count: 1
apis:
- baseURL: https://platform.qa.com/restapi
  baseurl_source: declared
  description: The Learning Management System API from Cloud Academy — 9 operation(s) for learning management system.
  name: Cloud Academy Learning Management System API
  phrasing_intents:
  - id: v1_content_catalog_list
    intent: List the deprecated v1 content catalog
    question: Is there still a v1 endpoint for the content catalog?
  - id: v1_content_get_entity
    intent: Get a v1 content item by UUID
    question: How do I fetch one item from the v1 content catalog?
  - id: v2_company_progress_list
    intent: List company-wide content progress
    question: How far along are all members of my company in learning?
  - id: v2_content_catalog_list
    intent: List the v2 content catalog
    question: What courses, quizzes and labs are in the v2 content catalog?
  - id: v2_content_get_entity
    intent: Get a v2 content item by UUID
    question: How do I fetch one item from the v2 content catalog?
  - id: v2_user_progress_list
    intent: Show my own progress (deprecated v2)
    question: How far have I progressed in my learning?
  - id: v2_user_progress_detail
    intent: Show another user's progress (deprecated v2)
    question: How far along is a specific team member in their learning?
  - id: v3_user_progress_list
    intent: Show logged-in user's learning progress
    question: How far has the logged-in user gotten through their learning?
  phrasing_ops: 9
  slug: cloud-academy-learning-management-system-api
- baseURL: https://platform.qa.com/restapi
  baseurl_source: declared
  description: The Organizations API from Cloud Academy — 5 operation(s) for organizations.
  name: Cloud Academy Organizations API
  phrasing_intents:
  - id: v1_organizations_accounts_members
    intent: Remove members from the company
    question: How do I remove several people from my company at once?
  - id: v1_organizations_accounts_teams_list
    intent: List all teams in the company
    question: Which teams exist in my company?
  - id: v1_organizations_accounts_teams_create
    intent: Create a new team
    question: How do I create a new team inside the company?
  - id: v1_organizations_accounts_teams_read
    intent: Get a team's details
    question: What are the details of a specific team?
  - id: v1_organizations_accounts_teams_partial_update
    intent: Update a team
    question: How do I rename an existing team?
  - id: v1_organizations_accounts_teams_delete
    intent: Delete a team
    question: How do I delete a team from the company?
  - id: v1_organizations_accounts_teams_members_read
    intent: List the members of a team
    question: Who are the members of a particular team?
  - id: v1_organizations_accounts_teams_members_create
    intent: Add members to a team
    question: How do I add several people to a team at once?
  phrasing_ops: 10
  slug: cloud-academy-organizations-api
- baseURL: https://platform.qa.com/restapi
  baseurl_source: declared
  description: The Reports API from Cloud Academy — 32 operation(s) for reports.
  name: Cloud Academy Reports API
  phrasing_intents:
  - id: v1_reports_certifications_create
    intent: Trigger a certification report
    question: How do I generate a report listing members' course certifications?
  - id: v1_reports_content-access_create
    intent: Trigger a content access report
    question: How do I get a list of content members accessed in a period?
  - id: v1_reports_content-inventory-export_create
    intent: Trigger a content inventory report
    question: How do I generate a report of every course, module and video in the catalog?
  - id: v1_reports_content-progress_create
    intent: Trigger a content progress report (DEPRECATED)
    question: Can I still generate a content progress report with the deprecated endpoint?
  - id: v1_reports_content-skills-export_create
    intent: Trigger a content skills report (DEPRECATED)
    question: Is the deprecated content-skills-export still available for my reports?
  - id: v1_reports_course-uplift-export_create
    intent: Trigger a course uplift report
    question: How do I generate a course uplift report?
  - id: v1_reports_cpe-score-export_create
    intent: Trigger a CPE credit score report
    question: How do I generate a report of CPE credits scored by members?
  - id: v1_reports_custom-reports_list
    intent: List available custom reports
    question: Which custom reports can I generate?
  phrasing_ops: 33
  slug: cloud-academy-reports-api
artifact_total: 18
collections:
- collection_type: open
  name: QA Learning Management System API
  slug: open-cloud-academy-learning-management-system-api
- collection_type: open
  name: QA Learning Management System Organizations API
  slug: open-cloud-academy-organizations-api
- collection_type: open
  name: QA Learning Management System Reports API
  slug: open-cloud-academy-reports-api
common:
- group: commercial
  href: https://artifacts.apis.io/cloud-academy/plans/cloud-academy-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cloud-academy-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/cloud-academy/capabilities/cloud-academy-capability-edges.yml
  title: Cloud Academy Business Capability Map
  type: CapabilityMap
  url: capabilities/cloud-academy-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/cloud-academy/overlays/cloud-academy-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cloud-academy-openapi-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://cloudacademy.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://platform.qa.com/restapi/docs/swagger/
- group: docs
  title: ''
  type: Documentation
  url: https://support.platform.qa.com/hc/en-us/articles/360040446031-Cloud-Academy-API
- group: docs
  title: ''
  type: APIReference
  url: https://platform.qa.com/restapi/docs/swagger/
- group: start
  title: ''
  type: GettingStarted
  url: https://support.platform.qa.com/hc/en-us/articles/360040446031-Cloud-Academy-API
- group: operate
  title: ''
  type: Support
  url: https://support.platform.qa.com/hc/en-us
- group: company
  title: ''
  type: Blog
  url: https://www.qa.com/resources/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/cloudacademy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.platform.qa.com
- group: operate
  href: https://artifacts.apis.io/cloud-academy/lifecycle/cloud-academy-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/cloud-academy-lifecycle.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://platform.qa.com/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://platform.qa.com/login/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.qa.com/legal-privacy/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.qa.com/legal-privacy/privacy-notice/
- group: auth
  href: https://artifacts.apis.io/cloud-academy/authentication/cloud-academy-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cloud-academy-authentication.yml
- group: auth
  href: https://artifacts.apis.io/cloud-academy/scopes/cloud-academy-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/cloud-academy-scopes.yml
- group: design
  href: https://artifacts.apis.io/cloud-academy/conventions/cloud-academy-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cloud-academy-conventions.yml
- group: design
  href: https://artifacts.apis.io/cloud-academy/errors/cloud-academy-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cloud-academy-problem-types.yml
- group: operate
  href: https://artifacts.apis.io/cloud-academy/rate-limits/cloud-academy-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cloud-academy-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/cloud-academy/lifecycle/cloud-academy-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/cloud-academy-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/cloud-academy/conformance/cloud-academy-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cloud-academy-conformance.yml
- group: design
  href: https://artifacts.apis.io/cloud-academy/data-model/cloud-academy-data-model.yml
  title: ''
  type: DataModel
  url: data-model/cloud-academy-data-model.yml
- group: agent
  href: https://artifacts.apis.io/cloud-academy/mcp/cloud-academy-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/cloud-academy-mcp.yml
- group: agent
  href: https://artifacts.apis.io/cloud-academy/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/cloud-academy/llms/cloud-academy-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cloud-academy-llms.txt
- group: agent
  href: https://artifacts.apis.io/cloud-academy/agentic-access/cloud-academy-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cloud-academy-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/cloud-academy/security/cloud-academy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cloud-academy-domain-security.yml
- group: other
  href: https://artifacts.apis.io/cloud-academy/privacy/cloud-academy-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cloud-academy-privacy-policy.yml
created: '2026-07-17'
description: Cloud Academy is a hands-on technology skills training platform, now operating as the QA Learning Platform (cloudacademy.com redirects to platform.qa.com). It combines self-paced course content with hands-on labs, learning paths, quizzes, and exams across cloud, security, and software disciplines. Its public REST API lets enterprise administrators integrate the platform with internal business systems — browsing the content catalog, managing organization teams and members, and generating asynchronous reports on learner activity, progress, and skills. Authentication is OAuth2 client-credentials and the public API is rate-limited to 100 requests per minute. Cloud Academy was surfaced as a 500 Global portfolio company and enriched into the API Evangelist network from its live Swagger definition.
finops:
- has_sources: true
  method: derived
  name: Cloud Academy Finops
  primary_unit: user
  service_category: ''
  slug: cloud-academy-finops
  template: false
image: https://assets.platform.qa.com/hanami/static/favicon-platform/apple-touch-icon.png
layout: provider
modified: '2026-07-18'
name: Cloud Academy
nav: Providers
network: true
overview: 'Cloud Academy publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Learning Management System API, Organizations API, and Reports API. Tagged areas include Company, Training, Education, LMS, and Cloud Computing.


  The Cloud Academy catalog on APIs.io includes 1 Spectral governance ruleset.


  Cloud Academy''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 24 more developer resources.'
plans:
- name: Cloud Academy Plans Pricing
  plan_count: 10
  slug: cloud-academy-plans-pricing
- name: Cloud Academy Price Estimates
  plan_count: 0
  slug: cloud-academy-price-estimates
random_paper: 24
rate_limits:
- limit_count: 3
  name: Cloud Academy Rate Limits
  slug: cloud-academy-rate-limits
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: Cloud Academy API Rules
  rule_count: 43
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 2
  slug: cloud-academy-rules
scopes:
- name: Cloud Academy Scopes
  scope_count: 0
  slug: cloud-academy-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: developing
  composite: 52.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.94
      facet: regulatory
      mean: 18.4
      score: 31.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 51.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.62
  coverage:
    artifact_dirs: 33
    catalog_earned: 68.5
    catalog_earned_first_party: 24.0
    catalog_gap: 46.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 18.2
    contract_quality: 50.4
    developer_ergonomics: 57.6
    discoverability: 73.2
    operational_transparency: 54.8
  previous_composite: 52.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 31.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/cloud-academy/cloud-academy-2026-07-25T205650.png
security:
- kind: authentication
  name: Cloud Academy Authentication
  slug: cloud-academy-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Cloud Academy Domain Security
  slug: cloud-academy-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: Browse the QA content catalog
  slug: cloud-academy-browse-content-catalog
  url: https://artifacts.apis.io/cloud-academy/skills/cloud-academy-browse-content-catalog.md
- name: Manage organization teams and members
  slug: cloud-academy-manage-teams-and-members
  url: https://artifacts.apis.io/cloud-academy/skills/cloud-academy-manage-teams-and-members.md
- name: Run and retrieve a report
  slug: cloud-academy-run-and-retrieve-report
  url: https://artifacts.apis.io/cloud-academy/skills/cloud-academy-run-and-retrieve-report.md
slug: cloud-academy
tags:
- Company
- Training
- Education
- LMS
- Cloud Computing
- Skills
- Reporting
- E-Learning
website: https://cloudacademy.com
---
