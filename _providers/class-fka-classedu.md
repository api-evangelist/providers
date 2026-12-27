---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 13
  human_in_the_loop: 0
  name: Class (fka ClassEDU) Agentic Access
  operation_count: 21
  slug: class-fka-classedu-agentic-access
  summary_line: 21 operations · 13 acting
api_count: 1
apis:
- baseURL: https://your-organization.class.com/api/v1
  baseurl_source: declared
  description: Create, read, update and remove classes.
  name: Class (fka ClassEDU) Classes API
  slug: class-fka-classedu-classes-api
- baseURL: https://your-organization.class.com/api/v1
  baseurl_source: declared
  description: Enroll learners into classes and manage their enrollment records.
  name: Class (fka ClassEDU) Enrollments API
  slug: class-fka-classedu-enrollments-api
- baseURL: https://your-organization.class.com/api/v1
  baseurl_source: declared
  description: Generate a one-time access link for a learner to join a class.
  name: Class (fka ClassEDU) Launch API
  slug: class-fka-classedu-launch-api
- baseURL: https://your-organization.class.com/api/v1
  baseurl_source: declared
  description: Attendance and engagement metrics reporting.
  name: Class (fka ClassEDU) Reporting API
  slug: class-fka-classedu-reporting-api
- baseURL: https://your-organization.class.com/api/v1
  baseurl_source: declared
  description: Manage the scheduled dates (sessions) for a class.
  name: Class (fka ClassEDU) Schedules API
  slug: class-fka-classedu-schedules-api
- baseURL: https://your-organization.class.com/api/v1
  baseurl_source: declared
  description: Manage reusable class templates.
  name: Class (fka ClassEDU) Templates API
  slug: class-fka-classedu-templates-api
- baseURL: https://your-organization.class.com/api/v1
  baseurl_source: declared
  description: Manage non-learner users (instructors, admins).
  name: Class (fka ClassEDU) Users API
  slug: class-fka-classedu-users-api
artifact_total: 21
collections:
- collection_type: open
  name: Class Developer Classes API
  slug: open-class-fka-classedu-classes-api
- collection_type: open
  name: Class Developer Classes Enrollments API
  slug: open-class-fka-classedu-enrollments-api
- collection_type: open
  name: Class Developer Classes Launch API
  slug: open-class-fka-classedu-launch-api
- collection_type: open
  name: Class Developer Classes Reporting API
  slug: open-class-fka-classedu-reporting-api
- collection_type: open
  name: Class Developer Classes Schedules API
  slug: open-class-fka-classedu-schedules-api
- collection_type: open
  name: Class Developer Classes Templates API
  slug: open-class-fka-classedu-templates-api
- collection_type: open
  name: Class Developer Classes Users API
  slug: open-class-fka-classedu-users-api
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.class.com/blog/feed/
- group: auth
  href: https://artifacts.apis.io/class-fka-classedu/security/class-fka-classedu-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/class-fka-classedu-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/class-fka-classedu/security/class-fka-classedu-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/class-fka-classedu-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/class-fka-classedu/agentic-access/class-fka-classedu-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/class-fka-classedu-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/class-fka-classedu/authentication/class-fka-classedu-authentication.yml
  title: ''
  type: Authentication
  url: authentication/class-fka-classedu-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.class.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.class.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.class.com/
- group: docs
  title: ''
  type: APIReference
  url: https://developer.class.com/
- group: operate
  title: ''
  type: Support
  url: https://support.class.com/
- group: company
  title: ''
  type: Blog
  url: https://www.class.com/blog/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.class.com/
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.class.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.class.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.class.com/privacy-policy/
- group: start
  title: ''
  type: Demo
  url: https://www.class.com/demo/
- group: docs
  href: https://artifacts.apis.io/class-fka-classedu/openapi/_original/class-fka-classedu-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/class-fka-classedu-openapi.yml
- group: design
  href: https://artifacts.apis.io/class-fka-classedu/conventions/class-fka-classedu-conventions.yml
  title: ''
  type: Conventions
  url: conventions/class-fka-classedu-conventions.yml
- group: design
  href: https://artifacts.apis.io/class-fka-classedu/errors/class-fka-classedu-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/class-fka-classedu-problem-types.yml
- group: design
  href: https://artifacts.apis.io/class-fka-classedu/lifecycle/class-fka-classedu-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/class-fka-classedu-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/class-fka-classedu/conformance/class-fka-classedu-conformance.yml
  title: ''
  type: Conformance
  url: conformance/class-fka-classedu-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.class.com/
- group: agent
  href: https://artifacts.apis.io/class-fka-classedu/mcp/class-fka-classedu-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/class-fka-classedu-mcp.yml
- group: agent
  href: https://artifacts.apis.io/class-fka-classedu/llms/class-fka-classedu-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/class-fka-classedu-llms.txt
- group: design
  href: https://artifacts.apis.io/class-fka-classedu/data-model/class-fka-classedu-data-model.yml
  title: ''
  type: DataModel
  url: data-model/class-fka-classedu-data-model.yml
- group: other
  href: https://artifacts.apis.io/class-fka-classedu/overlays/class-fka-classedu-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/class-fka-classedu-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/class-fka-classedu/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/class-fka-classedu/terms/class-fka-classedu-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/class-fka-classedu-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/class-fka-classedu/privacy/class-fka-classedu-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/class-fka-classedu-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/class-fka-classedu/eligibility/class-fka-classedu-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/class-fka-classedu-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/class-fka-classedu/ai-preferences/class-fka-classedu-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/class-fka-classedu-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/class-fka-classedu/data-license/class-fka-classedu-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/class-fka-classedu-data-license.yml
created: '2026-07-17'
description: Class (fka ClassEDU) is a virtual classroom platform, founded in 2020 by education-technology leader Michael Chasen, that adds a full teaching and learning layer on top of Zoom and Microsoft Teams for K-12, higher education, government, and corporate training. The platform provides interactive course setup and templates, real-time engagement analytics and attendance tracking, enhanced breakout rooms, polls, whiteboards, auto transcription, an AI assistant, proctoring, and LMS integrations. Class also publishes a REST developer API (developer.class.com) that lets administrators and integrators provision classes, manage enrollments, generate learner launch links, schedule class dates, manage class templates, manage non-learner users, and pull attendance and engagement reporting, authenticated with a per-organization API key presented as a Bearer token and gated by permission scopes.
image: https://www.class.com/wp-content/uploads/2022/12/class_logo.svg
layout: provider
modified: '2026-10-06'
name: Class (fka ClassEDU)
nav: Providers
network: true
overview: 'Class (fka ClassEDU) publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Classes API, Enrollments API, Launch API, and 4 more. Tagged areas include Company, Education, EdTech, Virtual Classroom, and LMS.


  The Class (fka ClassEDU) catalog on APIs.io includes 1 Spectral governance ruleset.


  Class (fka ClassEDU)''s developer surface includes authentication, documentation, API reference, support, engineering blog, and 27 more developer resources.'
random_paper: 22
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Class (fka ClassEDU) API Rules
  rule_count: 55
  severity_counts:
    error: 52
    hint: 0
    info: 1
    warn: 2
  slug: class-fka-classedu-rules
score:
  band: thin
  composite: 36.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.74
      facet: regulatory
      mean: 18.4
      score: 23.3
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 33.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.0
  coverage:
    artifact_dirs: 25
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 18.2
    contract_quality: 18.9
    developer_ergonomics: 43.6
    discoverability: 73.2
    operational_transparency: 14.3
  previous_composite: 36.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 7
      marker_coverage: 100.0
      total: 7
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 23.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/class-fka-classedu/class-fka-classedu-2026-07-25T205514.png
security:
- kind: authentication
  name: Class (fka ClassEDU) Authentication
  slug: class-fka-classedu-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Class (fka ClassEDU) Domain Security
  slug: class-fka-classedu-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Class (fka ClassEDU) Trust Center
  slug: class-fka-classedu-trust-center
  summary_line: SOC 2, ISO 27001
skill_count: 2
skills:
- name: Pull attendance and engagement reporting for a class
  slug: class-fka-classedu-attendance-reporting
  url: https://artifacts.apis.io/class-fka-classedu/skills/class-fka-classedu-attendance-reporting.md
- name: Provision a class and enroll a learner
  slug: class-fka-classedu-provision-and-enroll
  url: https://artifacts.apis.io/class-fka-classedu/skills/class-fka-classedu-provision-and-enroll.md
slug: class-fka-classedu
tags:
- Company
- Education
- EdTech
- Virtual Classroom
- LMS
- E-Learning
- Training
- Zoom
- Microsoft Teams
- Attendance
website: https://www.class.com/
---
