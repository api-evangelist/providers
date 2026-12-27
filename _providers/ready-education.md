---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
  - security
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
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: platform
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 51.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 27
  human_in_the_loop: 0
  name: Ready Education Agentic Access
  operation_count: 54
  slug: ready-education-agentic-access
  summary_line: 54 operations · 27 acting
api_count: 1
apis:
- description: 'SOAP/XML web services for real-time, bi-directional integration with CampusGroups: CreateUpdate operations to create or update users, events, members, transactions, academic and work experiences and r'
  name: CampusGroups Data API (SOAP)
  slug: data-api
- description: OAuth-protected Model Context Protocol endpoint advertised by the www.readyeducation.com WordPress site through its /.well-known/oauth-protected-resource document (scope mcp). Anonymous requests recei
  name: Ready Education Website MCP Server
  slug: website-mcp
- baseURL: https://school.service.campusgroups.com/data/v1
  baseurl_source: declared
  description: Endpoint to retrieve academic_experiences, it returns a query id that can be used to retrieve the results of the query. Use [Request Academic Experiences](#tag/Academic-Experiences/operation/requestAc
  name: Ready Education Academic Experiences API
  slug: ready-education-academic-experiences-api
- baseURL: https://school.service.campusgroups.com/data/v1
  baseurl_source: declared
  description: Endpoint to retrieve announcement recipients, it returns a query id that can be used to retrieve the results of the query. Use [Request Announcement Recipients](#tag/Announcement-Recipients/operation/
  name: Ready Education Announcement Recipients API
  slug: ready-education-announcement-recipients-api
- baseURL: https://school.service.campusgroups.com/data/v1
  baseurl_source: declared
  description: Endpoint to retrieve announcements, it returns a query id that can be used to retrieve the results of the query. Use [Request Announcements](#tag/Announcements/operation/requestAnnouncements) to reque
  name: Ready Education Announcements API
  slug: ready-education-announcements-api
- baseURL: https://school.service.campusgroups.com/data/v1
  baseurl_source: declared
  description: Endpoint to retrieve badge completions, it returns a query id that can be used to retrieve the results of the query. Use [Request Badge Completions](#tag/Badge-Completions/operation/requestBadgeComple
  name: Ready Education Badge Completions API
  slug: ready-education-badge-completions-api
- baseURL: https://school.service.campusgroups.com/data/v1
  baseurl_source: declared
  description: Endpoint to retrieve badges, it returns a query id that can be used to retrieve the results of the query. Use [Request Badges](#tag/Badges/operation/requestBadges) to request the data results of the q
  name: Ready Education Badges API
  slug: ready-education-badges-api
- baseURL: https://school.service.campusgroups.com/data/v1
  baseurl_source: declared
  description: Endpoint to retrieve budget_transactions, it returns a query id that can be used to retrieve the results of the query. Use [Request Budget Transactions](#tag/Budget-Transactions/operation/requestBudge
  name: Ready Education Budget Transactions API
  slug: ready-education-budget-transactions-api
- baseURL: https://school.service.campusgroups.com/data/v1
  baseurl_source: declared
  description: Endpoint to retrieve budgets, it returns a query id that can be used to retrieve the results of the query. Use [Request Budgets](#tag/Budgets/operation/requestBudgets) to request the data results of t
  name: Ready Education Budgets API
  slug: ready-education-budgets-api
- baseURL: https://school.service.campusgroups.com/data/v1
  baseurl_source: declared
  description: Endpoint to retrieve checklist items, it returns a query id that can be used to retrieve the results of the query. Use [Request Checklist Items](#tag/Checklist-Items/operation/requestChecklistItems) t
  name: Ready Education Checklist Items API
  slug: ready-education-checklist-items-api
- baseURL: https://school.service.campusgroups.com/data/v1
  baseurl_source: declared
  description: 'Endpoint to retrieve checklists, it returns a query id that can be used to retrieve the results of the query. Use [Request Checklists](#tag/Checklists/operation/requestChecklists) to request the data '
  name: Ready Education Checklists API
  slug: ready-education-checklists-api
- baseURL: https://school.service.campusgroups.com/data/v1
  baseurl_source: declared
  description: Endpoint to retrieve event_registration_options, it returns a query id that can be used to retrieve the results of the query. Use [Request Event Registration Options](#tag/Event-Registration-Options/o
  name: Ready Education Event Registration Options API
  slug: ready-education-event-registration-options-api
- baseURL: https://school.service.campusgroups.com/data/v1
  baseurl_source: declared
  description: Endpoint to retrieve events based on the specified start and end dates, it returns a query id that can be used to retrieve the results of the query. Use [Request Events](#tag/Events/operation/requestE
  name: Ready Education Events API
  slug: ready-education-events-api
- baseURL: https://school.service.campusgroups.com/data/v1
  baseurl_source: declared
  description: Endpoint to retrieve feed posts, it returns a query id that can be used to retrieve the results of the query. Use [Request Feed Posts](#tag/Feed-Posts/operation/requestFeedPosts) to request the data r
  name: Ready Education Feed Posts API
  slug: ready-education-feed-posts-api
- baseURL: https://school.service.campusgroups.com/data/v1
  baseurl_source: declared
  description: Endpoint to retrieve groups, it returns a query id that can be used to retrieve the results of the query. Use [Request Groups](#tag/Groups/operation/requestGroups) to request the data results of the q
  name: Ready Education Groups API
  slug: ready-education-groups-api
- baseURL: https://school.service.campusgroups.com/data/v1
  baseurl_source: declared
  description: Endpoint to retrieve members, it returns a query id that can be used to retrieve the results of the query. Use [Request Members](#tag/Members/operation/requestMembers) to request the data results of t
  name: Ready Education Members API
  slug: ready-education-members-api
- baseURL: https://school.service.campusgroups.com/data/v1
  baseurl_source: declared
  description: 'Endpoint to retrieve payments, it returns a query id that can be used to retrieve the results of the query. Use [Request Payments](#tag/Payments/operation/requestPayments) to request the data results '
  name: Ready Education Payments API
  slug: ready-education-payments-api
- baseURL: https://school.service.campusgroups.com/data/v1
  baseurl_source: declared
  description: Endpoint to retrieve room reservations, it returns a query id that can be used to retrieve the results of the query. Use [Request Room Reservations](#tag/Room-Reservations/operation/requestRoomReserva
  name: Ready Education Room Reservations API
  slug: ready-education-room-reservations-api
- baseURL: https://school.service.campusgroups.com/data/v1
  baseurl_source: declared
  description: Endpoint to retrieve rooms, it returns a query id that can be used to retrieve the results of the query. Use [Request Rooms](#tag/Rooms/operation/requestRooms) to request the data results of the query
  name: Ready Education Rooms API
  slug: ready-education-rooms-api
- baseURL: https://school.service.campusgroups.com/data/v1
  baseurl_source: declared
  description: Endpoint to retrieve rsvp, it returns a query id that can be used to retrieve the results of the query. Use [Request RSVP](#tag/RSVP/operation/requestRSVP) to request the data results of the query and
  name: Ready Education RSVP API
  slug: ready-education-rsvp-api
- baseURL: https://school.service.campusgroups.com/data/v1
  baseurl_source: declared
  description: Endpoint to retrieve store products, it returns a query id that can be used to retrieve the results of the query. Use [Request Store Products](#tag/Store-Products/operation/requestStoreProducts) to re
  name: Ready Education Store Products API
  slug: ready-education-store-products-api
- baseURL: https://school.service.campusgroups.com/data/v1
  baseurl_source: declared
  description: Endpoint to retrieve stores, it returns a query id that can be used to retrieve the results of the query. Use [Request Stores](#tag/Stores/operation/requestStores) to request the data results of the q
  name: Ready Education Stores API
  slug: ready-education-stores-api
- baseURL: https://school.service.campusgroups.com/data/v1
  baseurl_source: declared
  description: Endpoint to retrieve survey submissions, it returns a query id that can be used to retrieve the results of the query. Use [Request Survey Submissions](#tag/Survey-Submissions/operation/requestSurveySu
  name: Ready Education Survey Submissions API
  slug: ready-education-survey-submissions-api
- baseURL: https://school.service.campusgroups.com/data/v1
  baseurl_source: declared
  description: Endpoint to retrieve surveys, it returns a query id that can be used to retrieve the results of the query. Use [Request Surveys](#tag/Surveys/operation/requestSurveys) to request the data results of t
  name: Ready Education Surveys API
  slug: ready-education-surveys-api
- baseURL: https://school.service.campusgroups.com/data/v1
  baseurl_source: declared
  description: Endpoint to retrieve tags, it returns a query id that can be used to retrieve the results of the query. Use [Request Tags](#tag/Work-Experiences/operation/requestTags) to request the data results of t
  name: Ready Education Tags API
  slug: ready-education-tags-api
- baseURL: https://school.service.campusgroups.com/data/v1
  baseurl_source: declared
  description: Endpoint to retrieve tracks, it returns a query id that can be used to retrieve the results of the query. Use [Request Tracks](#tag/Tracks/operation/requestTracks) to request the data results of the q
  name: Ready Education Tracks API
  slug: ready-education-tracks-api
- baseURL: https://school.service.campusgroups.com/data/v1
  baseurl_source: declared
  description: Endpoint to retrieve users, it returns a query id that can be used to retrieve the results of the query. Use [Request Users](#tag/Users/operation/requestUsers) to request the data results of the query
  name: Ready Education Users API
  slug: ready-education-users-api
- baseURL: https://school.service.campusgroups.com/data/v1
  baseurl_source: declared
  description: Endpoint to retrieve work_experiences, it returns a query id that can be used to retrieve the results of the query. Use [Request Work Experiences](#tag/Work-Experiences/operation/requestWorkExperience
  name: Ready Education Work Experiences API
  slug: ready-education-work-experiences-api
- baseURL: https://school.service.campusgroups.com/data/v1
  baseurl_source: declared
  description: Endpoint to retrieve checkin, it returns a query id that can be used to retrieve the results of the query. Use Request Checkins to request the data results of the query and upon success of the query u
  name: Ready Education Check Ins API
  slug: ready-education-check-ins-api
artifact_total: 42
common:
- group: agent
  href: https://artifacts.apis.io/ready-education/agentic-access/ready-education-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ready-education-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/ready-education/rules/ready-education-rules.yml
  title: ''
  type: Spectral
  url: rules/ready-education-rules.yml
- group: design
  href: https://artifacts.apis.io/ready-education/json-ld/ready-education-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ready-education-context.jsonld
- group: design
  href: https://artifacts.apis.io/ready-education/vocabulary/ready-education-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ready-education-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/ready-education/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/ready-education/data-model/ready-education-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ready-education-data-model.yml
- group: design
  href: https://artifacts.apis.io/ready-education/conventions/ready-education-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ready-education-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.readyeducation.com/
- group: auth
  href: https://artifacts.apis.io/ready-education/authentication/ready-education-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ready-education-authentication.yml
- group: operate
  href: https://artifacts.apis.io/ready-education/lifecycle/ready-education-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/ready-education-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/ready-education/lifecycle/ready-education-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ready-education-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/ready-education/errors/ready-education-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ready-education-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ready-education/conformance/ready-education-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ready-education-conformance.yml
- group: other
  href: https://artifacts.apis.io/ready-education/overlays/ready-education-data-export-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/ready-education-data-export-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/ready-education/well-known/ready-education-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ready-education-well-known.yml
- group: other
  href: https://artifacts.apis.io/ready-education/hosts/ready-education-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/ready-education-hosts.yml
- group: build
  href: https://artifacts.apis.io/ready-education/integrations/ready-education-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/ready-education-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/ready-education/vendors/ready-education-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/ready-education-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.readyeducation.com/
- group: auth
  href: https://artifacts.apis.io/ready-education/security/ready-education-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/ready-education-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/ready-education/security/ready-education-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ready-education-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.readyeducation.com
- group: docs
  title: ''
  type: Documentation
  url: https://helpcenter.readyeducation.com/api-options
- group: operate
  title: ''
  type: HelpCenter
  url: https://helpcenter.readyeducation.com/
- group: operate
  title: ''
  type: Support
  url: https://support.readyeducation.com
- group: company
  title: ''
  type: Blog
  url: https://www.readyeducation.com/resources/articles/
- group: company
  title: ''
  type: Newsroom
  url: https://www.readyeducation.com/resources/news/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/novalsys
- group: build
  title: ''
  type: Integrations
  url: https://www.readyeducation.com/campusgroups/integrations/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.readyeducation.com/legal-notice/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.readyeducation.com/privacy/
- group: other
  href: https://artifacts.apis.io/ready-education/wsdl/ready-education-campusgroups-data-api.wsdl
  title: ''
  type: WSDL
  url: wsdl/ready-education-campusgroups-data-api.wsdl
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.readyeducation.com/privacy/
created: '2026-12-23'
description: Ready Education builds ReadyCampus, a campus engagement platform for higher education, and CampusGroups, its student engagement product for clubs, events, memberships, room reservations, payments and campus communications, along with the Dean conversational AI assistant and the Data Intelligence analytics module. For integrators CampusGroups exposes a SOAP Data API (CreateUpdate web services plus RSS feeds) for real-time provisioning from student information systems, and a read-only JSON Data Export API for bulk extraction of platform data into an institutional data warehouse, both authenticated per school with an API secret header.
image: https://www.readyeducation.com/wp-content/uploads/2026/03/ready-education-logo.svg
jsonld:
- class_count: 34
  name: Ready Education Context
  property_count: 270
  slug: ready-education-context
layout: provider
mcp_servers:
- description: Remote MCP server at www.readyeducation.com requiring OAuth.
  name: Ready Education website MCP server
  slug: ready-education-website-mcp-server
modified: '2026-12-23'
name: Ready Education
nav: Providers
network: true
overview: 'Ready Education publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 29 APIs, including Academic Experiences API, Announcement Recipients API, Announcements API, and 26 more. Tagged areas include Company, Higher Education, Student Engagement, Campus Events, and Education Technology.


  The Ready Education catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Ready Education''s developer surface includes authentication, documentation, support, engineering blog, and 29 more developer resources.'
plans:
- name: Ready Education Plans Pricing
  plan_count: 0
  slug: ready-education-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 0
  name: Ready Education Rate Limits
  slug: ready-education-rate-limits
rules:
- authorship: generated
  effective_rule_count: 75
  extends:
  - spectral:oas
  name: Ready Education API Rules
  rule_count: 34
  severity_counts:
    error: 30
    hint: 0
    info: 1
    warn: 3
  slug: ready-education-rules
score:
  band: developing
  composite: 44.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.64
      facet: regulatory
      mean: 18.4
      score: 29.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 43.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.29
  coverage:
    artifact_dirs: 26
    catalog_earned: 53.8
    catalog_earned_first_party: 0.0
    catalog_gap: 61.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 29.8
    contract_governance: 35.6
    contract_quality: 61.6
    developer_ergonomics: 36.6
    discoverability: 70.0
    operational_transparency: 26.2
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 27
    mcp: site-plugin
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    - jurisdiction: US
      standard: ferpa
    jurisdictions_satisfied: 2
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 29.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Ready Education Authentication
  slug: ready-education-authentication
  summary_line: 5 schemes
- kind: domain-security
  name: Ready Education Domain Security
  slug: ready-education-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Ready Education Trust Center
  slug: ready-education-trust-center
  summary_line: SOC 2, PCI DSS, SOC 2 Type 2, ISO 27001, ISO 42001, FERPA, WCAG 2.2 AA, TX-RAMP, PCI DSS v4.0, HECVAT
skill_count: 4
skills:
- name: ready-education-export-event-attendance
  slug: ready-education-export-event-attendance
  url: https://artifacts.apis.io/ready-education/skills/ready-education-export-event-attendance.md
- name: ready-education-export-users-and-memberships
  slug: ready-education-export-users-and-memberships
  url: https://artifacts.apis.io/ready-education/skills/ready-education-export-users-and-memberships.md
- name: ready-education-members-sync
  slug: ready-education-members-sync
  url: https://artifacts.apis.io/ready-education/skills/ready-education-members-sync.md
- name: ready-education-retrieve-and-request-users
  slug: ready-education-retrieve-and-request-users
  url: https://artifacts.apis.io/ready-education/skills/ready-education-retrieve-and-request-users.md
slug: ready-education
tags:
- Company
- Higher Education
- Student Engagement
- Campus Events
- Education Technology
- Data Export
- SOAP
website: https://www.readyeducation.com
---
