---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
    auth_clarity: negotiable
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 34
  human_in_the_loop: 0
  name: Paradox Agentic Access
  operation_count: 59
  slug: paradox-agentic-access
  summary_line: 59 operations · 34 acting
api_count: 1
apis:
- baseURL: https://api.paradox.ai
  baseurl_source: declared
  description: OAuth 2.0 token and JWT verification endpoints
  name: Paradox Authentication API
  slug: paradox-authentication-api
- baseURL: https://api.paradox.ai
  baseurl_source: declared
  description: Manage custom candidate attribute data
  name: Paradox Candidate Attributes API
  slug: paradox-candidate-attributes-api
- baseURL: https://api.paradox.ai
  baseurl_source: declared
  description: Manage candidates including creating, retrieving, updating, deleting, messaging, and unsubscribing
  name: Paradox Candidates API
  slug: paradox-candidates-api
- baseURL: https://api.paradox.ai
  baseurl_source: declared
  description: Access company-level data including conversations, groups, schools, areas, and AI assistant
  name: Paradox Company API
  slug: paradox-company-api
- baseURL: https://api.paradox.ai
  baseurl_source: declared
  description: Manage location areas
  name: Paradox Location Areas API
  slug: paradox-location-areas-api
- baseURL: https://api.paradox.ai
  baseurl_source: declared
  description: Manage location rooms
  name: Paradox Location Rooms API
  slug: paradox-location-rooms-api
- baseURL: https://api.paradox.ai
  baseurl_source: declared
  description: Manage locations including creating, retrieving, updating, deleting, and lookup by job location code
  name: Paradox Locations API
  slug: paradox-locations-api
- baseURL: https://api.paradox.ai
  baseurl_source: declared
  description: Access and generate reports
  name: Paradox Reporting API
  slug: paradox-reporting-api
- baseURL: https://api.paradox.ai
  baseurl_source: declared
  description: Manage interview scheduling, interviewers, settings, rooms, alerts, and history
  name: Paradox Scheduling API
  slug: paradox-scheduling-api
- baseURL: https://api.paradox.ai
  baseurl_source: declared
  description: Manage user location permissions
  name: Paradox User Permissions API
  slug: paradox-user-permissions-api
- baseURL: https://api.paradox.ai
  baseurl_source: declared
  description: Manage users including creating, retrieving, updating, deleting, deactivating, and reactivating
  name: Paradox Users API
  slug: paradox-users-api
artifact_total: 72
collections:
- collection_type: postman
  name: Paradox Authentication API
  slug: postman-paradox-authentication-api
- collection_type: postman
  name: Paradox Authentication Candidate Attributes API
  slug: postman-paradox-candidate-attributes-api
- collection_type: postman
  name: Paradox Authentication Candidates API
  slug: postman-paradox-candidates-api
- collection_type: postman
  name: Paradox Authentication Company API
  slug: postman-paradox-company-api
- collection_type: postman
  name: Paradox Authentication Location Areas API
  slug: postman-paradox-location-areas-api
- collection_type: postman
  name: Paradox Authentication Location Rooms API
  slug: postman-paradox-location-rooms-api
- collection_type: postman
  name: Paradox Authentication Locations API
  slug: postman-paradox-locations-api
- collection_type: postman
  name: Paradox Authentication Reporting API
  slug: postman-paradox-reporting-api
- collection_type: postman
  name: Paradox Authentication Scheduling API
  slug: postman-paradox-scheduling-api
- collection_type: postman
  name: Paradox Authentication User Permissions API
  slug: postman-paradox-user-permissions-api
- collection_type: postman
  name: Paradox Authentication Users API
  slug: postman-paradox-users-api
- collection_type: open
  name: Paradox API
  slug: open-paradox-api
- collection_type: open
  name: Paradox Authentication API
  slug: open-paradox-authentication-api
- collection_type: open
  name: Paradox Authentication Candidate Attributes API
  slug: open-paradox-candidate-attributes-api
- collection_type: open
  name: Paradox Authentication Candidates API
  slug: open-paradox-candidates-api
- collection_type: open
  name: Paradox Authentication Company API
  slug: open-paradox-company-api
- collection_type: open
  name: Paradox Authentication Location Areas API
  slug: open-paradox-location-areas-api
- collection_type: open
  name: Paradox Authentication Location Rooms API
  slug: open-paradox-location-rooms-api
- collection_type: open
  name: Paradox Authentication Locations API
  slug: open-paradox-locations-api
- collection_type: open
  name: Paradox Authentication Reporting API
  slug: open-paradox-reporting-api
- collection_type: open
  name: Paradox Authentication Scheduling API
  slug: open-paradox-scheduling-api
- collection_type: open
  name: Paradox Authentication User Permissions API
  slug: open-paradox-user-permissions-api
- collection_type: open
  name: Paradox Authentication Users API
  slug: open-paradox-users-api
common:
- group: design
  href: https://artifacts.apis.io/paradox/rules/paradox-rules.yml
  title: ''
  type: Spectral
  url: rules/paradox-rules.yml
- group: design
  href: https://artifacts.apis.io/paradox/rules/paradox-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/paradox-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/paradox/json-ld/paradox-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/paradox-context.jsonld
- group: design
  href: https://artifacts.apis.io/paradox/vocabulary/paradox-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/paradox-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/paradox/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/paradox/data-model/paradox-data-model.yml
  title: ''
  type: DataModel
  url: data-model/paradox-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.paradox.ai/legal/security
- group: design
  href: https://artifacts.apis.io/paradox/errors/paradox-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/paradox-problem-types.yml
- group: design
  href: https://artifacts.apis.io/paradox/conformance/paradox-conformance.yml
  title: ''
  type: Conformance
  url: conformance/paradox-conformance.yml
- group: agent
  href: https://artifacts.apis.io/paradox/llms/paradox-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/paradox-llms.txt
- group: other
  href: https://artifacts.apis.io/paradox/hosts/paradox-hosts.yml
  title: ''
  type: Hosts
  url: hosts/paradox-hosts.yml
- group: build
  href: https://artifacts.apis.io/paradox/integrations/paradox-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/paradox-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/paradox/vendors/paradox-vendors.yml
  title: ''
  type: Vendors
  url: vendors/paradox-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.paradox.ai/news
- group: other
  title: ''
  type: Leadership
  url: https://www.paradox.ai/leadership/adam-godson
- group: auth
  href: https://artifacts.apis.io/paradox/security/paradox-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/paradox-trust-center.yml
- group: commercial
  href: https://artifacts.apis.io/paradox/plans/paradox-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/paradox-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/paradox/rate-limits/paradox-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/paradox-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/paradox/finops/paradox-finops.yml
  title: ''
  type: FinOps
  url: finops/paradox-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.paradox.ai/
- group: other
  href: https://artifacts.apis.io/paradox/capabilities/paradox-capability-edges.yml
  title: Paradox Business Capability Map
  type: CapabilityMap
  url: capabilities/paradox-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/paradox/overview
- group: agent
  href: https://artifacts.apis.io/paradox/agentic-access/paradox-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/paradox-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/paradox/security/paradox-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/paradox-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/paradox/authentication/paradox-authentication.yml
  title: ''
  type: Authentication
  url: authentication/paradox-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ParadoxAI
- group: start
  title: ''
  type: Portal
  url: https://readme.paradox.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://readme.paradox.ai/docs
- group: auth
  title: ''
  type: Authentication
  url: https://readme.paradox.ai/reference/authentication
- group: operate
  title: ''
  type: ChangeLog
  url: https://readme.paradox.ai/changelog
- group: operate
  title: ''
  type: StatusPage
  url: https://status.paradox.ai/
- group: start
  title: ''
  type: Login
  url: https://olivia.paradox.ai/login
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.paradox.ai/legal/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.paradox.ai/legal/service-terms
- group: auth
  title: ''
  type: Security
  url: https://www.paradox.ai/legal/security
- group: operate
  title: ''
  type: FAQ
  url: https://www.paradox.ai/faqs
- group: build
  title: ''
  type: Integrations
  url: https://www.paradox.ai/partners/integrations
- group: operate
  title: ''
  type: Contact
  url: https://www.paradox.ai/contact
- group: company
  title: ''
  type: Blog
  url: https://www.paradox.ai/blog
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/paradoxolivia
- group: company
  title: ''
  type: About
  url: https://www.paradox.ai/about
- group: docs
  href: https://artifacts.apis.io/paradox/openapi/_original/paradox-api-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/paradox-api-openapi.yml
- group: docs
  href: https://artifacts.apis.io/paradox/json-schema/paradox-candidate-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/paradox-candidate-schema.json
- group: design
  href: https://artifacts.apis.io/paradox/json-ld/paradox-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/paradox-context.jsonld
- group: commercial
  href: https://artifacts.apis.io/paradox/terms/paradox-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/paradox-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/paradox/eligibility/paradox-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/paradox-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/paradox/ai-preferences/paradox-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/paradox-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/paradox/data-license/paradox-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/paradox-data-license.yml
coverage:
  checked: '2026-12-10'
  detail: Readme documentation pages return HTTP 429, preventing access to machine-readable specs.
  evidence:
  - status: 429
    url: https://readme.paradox.ai/
  reason: js-rendered-docs
  state: unreadable
created: '2025-01-01'
description: Paradox provides a conversational AI hiring platform that automates candidate screening, interview scheduling, and hiring workflows via chat, SMS, and mobile-driven experiences. The solution integrates with existing ATS and HR systems, offering a conversational ATS, candidate experience agent, career site studio, and AI‑driven interview scheduling. It supports frontline workers and managers across industries such as retail, hospitality, healthcare, logistics, and manufacturing, delivering 24/7 dynamic candidate interactions and reducing time‑to‑hire. Paradox’s AI assistant Olivia engages candidates in natural language, gathers information, and coordinates interviews, helping companies streamline recruitment and improve candidate experience.
finops:
- has_sources: true
  method: generated
  name: Paradox Finops
  primary_unit: ''
  service_category: HR Technology
  slug: paradox-finops
  template: false
image: https://www.paradox.ai/images/paradox-logo.png
json_schemas:
- name: AiAssistant
  property_count: 3
  slug: paradox-aiassistant
- name: Area
  property_count: 4
  slug: paradox-area
- name: AreaCreate
  property_count: 2
  slug: paradox-areacreate
- name: Paradox Candidate
  property_count: 45
  slug: paradox-candidate
- name: CandidateCreate
  property_count: 43
  slug: paradox-candidatecreate
- name: CandidateUpdate
  property_count: 28
  slug: paradox-candidateupdate
- name: Conversation
  property_count: 6
  slug: paradox-conversation
- name: Group
  property_count: 2
  slug: paradox-group
- name: Interview
  property_count: 11
  slug: paradox-interview
- name: Interviewer
  property_count: 4
  slug: paradox-interviewer
- name: InterviewSettings
  property_count: 5
  slug: paradox-interviewsettings
- name: Location
  property_count: 12
  slug: paradox-location
- name: LocationCreate
  property_count: 8
  slug: paradox-locationcreate
- name: LocationPermission
  property_count: 3
  slug: paradox-locationpermission
- name: LocationUpdate
  property_count: 9
  slug: paradox-locationupdate
- name: Report
  property_count: 6
  slug: paradox-report
- name: Role
  property_count: 3
  slug: paradox-role
- name: Room
  property_count: 5
  slug: paradox-room
- name: RoomCreate
  property_count: 2
  slug: paradox-roomcreate
- name: SchoolArea
  property_count: 3
  slug: paradox-schoolarea
- name: SuccessResponse
  property_count: 1
  slug: paradox-successresponse
- name: User
  property_count: 14
  slug: paradox-user
- name: UserCreate
  property_count: 8
  slug: paradox-usercreate
- name: UserUpdate
  property_count: 8
  slug: paradox-userupdate
json_structures:
- name: Paradox Structure
  property_count: 0
  slug: paradox-structure
jsonld:
- class_count: 0
  name: Paradox Context
  property_count: 9
  slug: paradox-context
layout: provider
modified: '2026-05-19'
name: Paradox
nav: Providers
network: true
overview: 'Paradox publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Authentication API, Candidate Attributes API, Candidates API, and 8 more. Tagged areas include Artificial Intelligence, Candidate Screening, Chatbots, Conversational AI, and Hiring Automation.


  The Paradox catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Paradox''s developer surface includes authentication, developer portal, documentation, changelog, FAQ, engineering blog, and 42 more developer resources.'
plans:
- name: Paradox Plans Pricing
  plan_count: 1
  slug: paradox-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 1
  name: Paradox Rate Limits
  slug: paradox-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Paradox — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: paradox-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 116
  extends:
  - spectral:oas
  name: Paradox API Rules
  rule_count: 75
  severity_counts:
    error: 66
    hint: 0
    info: 2
    warn: 7
  slug: paradox-rules
scopes:
- name: Paradox Scopes
  scope_count: 0
  slug: paradox-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: developing
  composite: 54.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.82
      facet: regulatory
      mean: 20.4
      score: 32.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.04
  coverage:
    artifact_dirs: 40
    catalog_earned: 60.4
    catalog_earned_first_party: 0.0
    catalog_gap: 54.6
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 31.8
    contract_quality: 66.5
    developer_ergonomics: 42.4
    discoverability: 76.8
    operational_transparency: 40.5
  previous_composite: 54.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 11
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 32.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/paradox/paradox-2026-06-20T191353.png
security:
- kind: authentication
  name: Paradox Authentication
  slug: paradox-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Paradox Domain Security
  slug: paradox-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Paradox Trust Center
  slug: paradox-trust-center
  summary_line: SOC 2, ISO 27001
skill_count: 2
skills:
- name: paradox-create-and-retrieve-user
  slug: paradox-create-and-retrieve-user
  url: https://artifacts.apis.io/paradox/skills/paradox-create-and-retrieve-user.md
- name: paradox-schedule-shortlist-review
  slug: paradox-schedule-shortlist-review
  url: https://artifacts.apis.io/paradox/skills/paradox-schedule-shortlist-review.md
slug: paradox
tags:
- Artificial Intelligence
- Candidate Screening
- Chatbots
- Conversational AI
- Hiring Automation
- HR Technology
- Interview Scheduling
- Recruiting
- SMS
- Talent Acquisition
website: https://www.paradox.ai/
---
