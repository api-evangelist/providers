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
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 54.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 84
  human_in_the_loop: 2
  name: Humand Agentic Access
  operation_count: 134
  slug: humand-agentic-access
  summary_line: 134 operations · 84 acting · 2 human-in-the-loop
api_count: 2
apis:
- baseURL: https://api-prod.humand.co/public/api/v1
  baseurl_source: declared
  description: Acknowledgement's CRUD endpoints
  name: Humand Acknowledgements API
  slug: humand-acknowledgements-api
- baseURL: https://api-prod.humand.co/public/api/v1
  baseurl_source: declared
  description: API Key management endpoints for rotation, revocation, and IP allowlisting
  name: Humand API Keys API
  slug: humand-api-keys-api
- baseURL: https://api-prod.humand.co/public/api/v1
  baseurl_source: declared
  description: Article's CRUD endpoints
  name: Humand Article API
  slug: humand-article-api
- baseURL: https://api-prod.humand.co/public/api/v1
  baseurl_source: declared
  description: '**DEPRECATED:** Chat endpoints are deprecated. Please use the new Marty API instead: https://api-prod.humand.co/marty/docs/swagger-ui/index.html#/'
  name: Humand Chats API
  slug: humand-chats-api
- baseURL: https://api-prod.humand.co/public/api/v1
  baseurl_source: declared
  description: Competencies endpoints
  name: Humand Competencies API
  slug: humand-competencies-api
- baseURL: https://api-prod.humand.co/public/api/v1
  baseurl_source: declared
  description: Courses endpoints
  name: Humand Courses API
  slug: humand-courses-api
- baseURL: https://api-prod.humand.co/public/api/v1
  baseurl_source: declared
  description: Departments endpoints
  name: Humand Departments API
  slug: humand-departments-api
- baseURL: https://api-prod.humand.co/public/api/v1
  baseurl_source: declared
  description: Document's CRUD endpoints
  name: Humand Document API
  slug: humand-document-api
- baseURL: https://api-prod.humand.co/public/api/v1
  baseurl_source: declared
  description: Exchanges's endpoints
  name: Humand Exchanges API
  slug: humand-exchanges-api
- baseURL: https://api-prod.humand.co/public/api/v1
  baseurl_source: declared
  description: File's CRUD endpoints
  name: Humand File API
  slug: humand-file-api
- baseURL: https://api-prod.humand.co/public/api/v1
  baseurl_source: declared
  description: The forms API from Humand, for forms.
  name: Humand Forms API
  slug: humand-forms-api
- baseURL: https://api-prod.humand.co/public/api/v1
  baseurl_source: declared
  description: Goal formulas endpoints
  name: Humand Goal formulas API
  slug: humand-goal-formulas-api
- baseURL: https://api-prod.humand.co/public/api/v1
  baseurl_source: declared
  description: The Goals API from Humand, for goals.
  name: Humand Goals API
  slug: humand-goals-api
- baseURL: https://api-prod.humand.co/public/api/v1
  baseurl_source: declared
  description: Groups endpoints
  name: Humand Groups API
  slug: humand-groups-api
- baseURL: https://api-prod.humand.co/public/api/v1
  baseurl_source: declared
  description: Job positions endpoints
  name: Humand Job Positions API
  slug: humand-job-positions-api
- baseURL: https://api-prod.humand.co/public/api/v1
  baseurl_source: declared
  description: Knowledge Libraries endpoints
  name: Humand Knowledge Libraries API
  slug: humand-knowledge-libraries-api
- baseURL: https://api-prod.humand.co/public/api/v1
  baseurl_source: declared
  description: Learning paths endpoints
  name: Humand Learning Paths API
  slug: humand-learning-paths-api
- baseURL: https://api-prod.humand.co/public/api/v1
  baseurl_source: declared
  description: Learning sessions endpoints
  name: Humand Learning Sessions API
  slug: humand-learning-sessions-api
- baseURL: https://api-prod.humand.co/public/api/v1
  baseurl_source: declared
  description: Post's CRUD endpoints
  name: Humand Post API
  slug: humand-post-api
- baseURL: https://api-prod.humand.co/public/api/v1
  baseurl_source: declared
  description: Products's endpoints
  name: Humand Products API
  slug: humand-products-api
- baseURL: https://api-prod.humand.co/public/api/v1
  baseurl_source: declared
  description: Instance profile fields endpoints
  name: Humand Profile Fields API
  slug: humand-profile-fields-api
- baseURL: https://api-prod.humand.co/public/api/v1
  baseurl_source: declared
  description: Regions endpoints
  name: Humand Regions API
  slug: humand-regions-api
- baseURL: https://api-prod.humand.co/public/api/v1
  baseurl_source: declared
  description: Segmentation's CRUD endpoints
  name: Humand Segmentation API
  slug: humand-segmentation-api
- baseURL: https://api-prod.humand.co/public/api/v1
  baseurl_source: declared
  description: Service management endpoints
  name: Humand Service Management API
  slug: humand-service-management-api
- baseURL: https://api-prod.humand.co/public/api/v1
  baseurl_source: declared
  description: Shifts endpoints
  name: Humand Shifts API
  slug: humand-shifts-api
- baseURL: https://api-prod.humand.co/public/api/v1
  baseurl_source: declared
  description: Sites endpoints
  name: Humand Sites API
  slug: humand-sites-api
- baseURL: https://api-prod.humand.co/public/api/v1
  baseurl_source: declared
  description: Time off's endpoints
  name: Humand Time Off API
  slug: humand-time-off-api
- baseURL: https://api-prod.humand.co/public/api/v1
  baseurl_source: declared
  description: Time tracking's endpoints
  name: Humand Time Tracking API
  slug: humand-time-tracking-api
- baseURL: https://api-prod.humand.co/public/api/v1
  baseurl_source: declared
  description: User's CRUD endpoints
  name: Humand User API
  slug: humand-user-api
- baseURL: https://api-prod.humand.co/public/api/v1
  baseurl_source: declared
  description: Work schedules (Horarios Laborales) endpoints
  name: Humand Work Schedules API
  slug: humand-work-schedules-api
artifact_total: 47
common:
- group: agent
  href: https://artifacts.apis.io/humand/agentic-access/humand-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/humand-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/humand/rate-limits/humand-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/humand-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/humand/rules/humand-rules.yml
  title: ''
  type: Spectral
  url: rules/humand-rules.yml
- group: design
  href: https://artifacts.apis.io/humand/json-ld/humand-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/humand-context.jsonld
- group: design
  href: https://artifacts.apis.io/humand/vocabulary/humand-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/humand-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/humand/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/humand/data-model/humand-data-model.yml
  title: ''
  type: DataModel
  url: data-model/humand-data-model.yml
- group: operate
  href: https://artifacts.apis.io/humand/changelog/humand-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/humand-changelog.yml
- group: design
  href: https://artifacts.apis.io/humand/conventions/humand-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/humand-conventions.yml
- group: design
  href: https://artifacts.apis.io/humand/conventions/humand-conventions.yml
  title: ''
  type: Conventions
  url: conventions/humand-conventions.yml
- group: start
  href: https://artifacts.apis.io/humand/sandbox/humand-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/humand-sandbox.yml
- group: operate
  href: https://artifacts.apis.io/humand/lifecycle/humand-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/humand-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/humand/lifecycle/humand-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/humand-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/humand/errors/humand-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/humand-error-codes.yml
- group: design
  href: https://artifacts.apis.io/humand/errors/humand-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/humand-problem-types.yml
- group: design
  href: https://artifacts.apis.io/humand/conformance/humand-conformance.yml
  title: ''
  type: Conformance
  url: conformance/humand-conformance.yml
- group: other
  href: https://artifacts.apis.io/humand/overlays/humand-operationids-security-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/humand-operationids-security-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/humand/llms/humand-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/humand-llms.txt
- group: agent
  href: https://artifacts.apis.io/humand/well-known/humand-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/humand-well-known.yml
- group: other
  href: https://artifacts.apis.io/humand/hosts/humand-hosts.yml
  title: ''
  type: Hosts
  url: hosts/humand-hosts.yml
- group: build
  href: https://artifacts.apis.io/humand/integrations/humand-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/humand-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/humand/vendors/humand-vendors.yml
  title: ''
  type: Vendors
  url: vendors/humand-vendors.yml
- group: build
  href: https://artifacts.apis.io/humand/packages/humand-packages.yml
  title: ''
  type: SDKs
  url: packages/humand-packages.yml
- group: build
  href: https://artifacts.apis.io/humand/packages/humand-packages.yml
  title: ''
  type: Packages
  url: packages/humand-packages.yml
- group: company
  title: ''
  type: Newsroom
  url: https://humand.co/en/press/humand-raises-66-million-in-series-a/
- group: start
  title: ''
  type: GettingStarted
  url: https://help.humand.co/hc/es-419/sections/21703883686035-Onboarding
- group: auth
  href: https://artifacts.apis.io/humand/authentication/humand-authentication.yml
  title: ''
  type: Authentication
  url: authentication/humand-authentication.yml
- group: auth
  href: https://artifacts.apis.io/humand/security/humand-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/humand-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://humand.co
- group: start
  title: ''
  type: DeveloperPortal
  url: https://help.humand.co/hc/en-us/categories/25584060245651-Developers
- group: docs
  title: ''
  type: Documentation
  url: https://help.humand.co/hc/en-us/sections/25608392785555-Humand-Public-API
- group: docs
  title: ''
  type: APIReference
  url: https://api-prod.humand.co/public/api/v1/api-docs/
- group: operate
  title: ''
  type: Support
  url: https://help.humand.co/hc/en-us
- group: company
  title: ''
  type: Blog
  url: https://humand.co/en/blog/
- group: operate
  title: ''
  type: Roadmap
  url: https://humand.co/en/roadmap/
- group: start
  title: ''
  type: Login
  url: https://app.humand.co/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://humand.co/en/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://humand.co/en/privacy-policy/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/humand-co
created: '2026-12-16'
description: Humand is an all-in-one HR and internal communications platform built for companies with deskless and frontline workforces, delivered as a mobile app and web administrator panel. It centralizes internal procedures such as onboarding, documents and payroll receipts, talent development, development plans and employee communication. Humand exposes a REST Public API, documented with Swagger, plus webhooks so HR systems can sync employee profiles and push documents in bulk. Backed by Y Combinator.
image: https://humandcdn.b-cdn.net/wp-content/uploads/2026/05/thumnail-newhome-1024x576.png
json_schemas:
- name: CreateDocumentFromBase64
  property_count: 9
  slug: humand-create-document-from-base64
- name: CreateLearningSession
  property_count: 17
  slug: humand-create-learning-session
- name: LearningSession
  property_count: 23
  slug: humand-learning-session
- name: Task
  property_count: 13
  slug: humand-task
- name: TimeOffRequest
  property_count: 3
  slug: humand-time-off-request
- name: UpdateLearningSession
  property_count: 15
  slug: humand-update-learning-session
jsonld:
- class_count: 120
  name: Humand Context
  property_count: 229
  slug: humand-context
layout: provider
modified: '2026-12-16'
name: Humand
nav: Providers
network: true
overview: 'Humand publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 30 APIs, including Acknowledgements API, API Keys API, Article API, and 27 more. Tagged areas include Company, Human Resources, HR Software, Internal Communications, and Employee Experience.


  The Humand catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Humand''s developer surface includes changelog, sandbox, getting-started guide, authentication, documentation, API reference, support, and 32 more developer resources.'
plans:
- name: Humand Plans Pricing
  plan_count: 0
  slug: humand-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 3
  name: Humand Rate Limits
  slug: humand-rate-limits
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Humand API Rules
  rule_count: 62
  severity_counts:
    error: 47
    hint: 0
    info: 1
    warn: 14
  slug: humand-rules
score:
  band: strong
  composite: 60.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.24
      facet: regulatory
      mean: 18.8
      score: 20.4
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 57.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.8
  coverage:
    artifact_dirs: 29
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 12.1
  facets:
    access_clarity: 27.7
    contract_governance: 35.6
    contract_quality: 72.5
    developer_ergonomics: 71.5
    discoverability: 85.7
    operational_transparency: 54.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 48.7
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 30
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 20.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: true
    score: 33.3
security:
- kind: authentication
  name: Humand Authentication
  slug: humand-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Humand Domain Security
  slug: humand-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 4
skills:
- name: manage-segmentations
  slug: humand-manage-segmentations
  url: https://artifacts.apis.io/humand/skills/humand-manage-segmentations.md
- name: offboard-employee
  slug: humand-offboard-employee
  url: https://artifacts.apis.io/humand/skills/humand-offboard-employee.md
- name: publish-post
  slug: humand-publish-post
  url: https://artifacts.apis.io/humand/skills/humand-publish-post.md
- name: sync-employee-record
  slug: humand-sync-employee-record
  url: https://artifacts.apis.io/humand/skills/humand-sync-employee-record.md
slug: humand
tags:
- Company
- Human Resources
- HR Software
- Internal Communications
- Employee Experience
- Frontline Workers
- Mobile
website: https://humand.co
---
