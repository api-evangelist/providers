---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Enterprise · Self-serve signup
  onboarding: self-serve
  pricing: enterprise
  public: false
  source:
  - authentication
  - scopes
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
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 38.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 13
  human_in_the_loop: 0
  name: Scout Agentic Access
  operation_count: 42
  slug: scoutforschools-com-agentic-access
  summary_line: 42 operations · 13 acting
api_count: 2
apis:
- baseURL: https://api.teachwithscout.com/v1
  baseurl_source: declared
  description: The Access tokens API from Scout, for access tokens.
  name: Scout Access tokens API
  slug: scoutforschools-com-access-tokens-api
- baseURL: https://api.teachwithscout.com/v1
  baseurl_source: declared
  description: The Attendance API from Scout, for attendance.
  name: Scout Attendance API
  slug: scoutforschools-com-attendance-api
- baseURL: https://api.teachwithscout.com/v1
  baseurl_source: declared
  description: The Enrollment invitations API from Scout, for enrollment invitations.
  name: Scout Enrollment invitations API
  slug: scoutforschools-com-enrollment-invitations-api
- baseURL: https://api.teachwithscout.com/v1
  baseurl_source: declared
  description: The Enrollment submissions API from Scout, for enrollment submissions.
  name: Scout Enrollment submissions API
  slug: scoutforschools-com-enrollment-submissions-api
- baseURL: https://api.teachwithscout.com/v1
  baseurl_source: declared
  description: The Master agreements API from Scout, for master agreements.
  name: Scout Master agreements API
  slug: scoutforschools-com-master-agreements-api
- baseURL: https://api.teachwithscout.com/v1
  baseurl_source: declared
  description: The OneRoster 1.1 API from Scout, for oneroster 1.1.
  name: Scout OneRoster 1.1 API
  slug: scoutforschools-com-oneroster-1-1-api
- baseURL: https://api.teachwithscout.com/v1
  baseurl_source: declared
  description: The OneRoster 1.2 API from Scout, for oneroster 1.2.
  name: Scout OneRoster 1.2 API
  slug: scoutforschools-com-oneroster-1-2-api
- baseURL: https://api.teachwithscout.com/v1
  baseurl_source: declared
  description: The Staff associations API from Scout, for staff associations.
  name: Scout Staff associations API
  slug: scoutforschools-com-staff-associations-api
artifact_total: 27
common:
- group: agent
  href: https://artifacts.apis.io/scoutforschools-com/agentic-access/scoutforschools-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/scoutforschools-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/scoutforschools-com/rules/scoutforschools-com-rules.yml
  title: ''
  type: Spectral
  url: rules/scoutforschools-com-rules.yml
- group: design
  href: https://artifacts.apis.io/scoutforschools-com/json-ld/scoutforschools-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/scoutforschools-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/scoutforschools-com/vocabulary/scoutforschools-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/scoutforschools-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/scoutforschools-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/scoutforschools-com/data-model/scoutforschools-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/scoutforschools-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/scoutforschools-com/changelog/scoutforschools-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/scoutforschools-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/scoutforschools-com/conventions/scoutforschools-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/scoutforschools-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/scoutforschools-com/conventions/scoutforschools-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/scoutforschools-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/scoutforschools-com/security/scoutforschools-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/scoutforschools-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/scoutforschools-com/scopes/scoutforschools-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/scoutforschools-com-scopes.yml
- group: design
  href: https://artifacts.apis.io/scoutforschools-com/lifecycle/scoutforschools-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/scoutforschools-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/scoutforschools-com/errors/scoutforschools-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/scoutforschools-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/scoutforschools-com/conformance/scoutforschools-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/scoutforschools-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/scoutforschools-com/overlays/scoutforschools-com-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/scoutforschools-com-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/scoutforschools-com/llms/scoutforschools-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/scoutforschools-com-llms.txt
- group: other
  href: https://artifacts.apis.io/scoutforschools-com/a2a/scoutforschools-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/scoutforschools-com-a2a.yml
- group: build
  href: https://artifacts.apis.io/scoutforschools-com/mcp/scoutforschools-com-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/scoutforschools-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/scoutforschools-com/mcp/scoutforschools-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/scoutforschools-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/scoutforschools-com/well-known/scoutforschools-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/scoutforschools-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/scoutforschools-com/hosts/scoutforschools-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/scoutforschools-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/scoutforschools-com/integrations/scoutforschools-com-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/scoutforschools-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/scoutforschools-com/vendors/scoutforschools-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/scoutforschools-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/scoutforschools-com/authentication/scoutforschools-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/scoutforschools-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/scoutforschools-com/security/scoutforschools-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/scoutforschools-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.scoutforschools.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.scoutforschools.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.scoutforschools.com/api-reference/introduction
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.scoutforschools.com/changelog
- group: company
  title: ''
  type: Blog
  url: https://www.scoutforschools.com/all-blogs
- group: operate
  title: ''
  type: Support
  url: https://www.scoutforschools.com/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.scoutforschools.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.scoutforschools.com/terms-of-service
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.scoutforschools.com/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/scout-edu/
- group: company
  title: ''
  type: Twitter
  url: https://x.com/scoutedu
created: '2026-12-23'
description: Scout (Scout Edu, Inc.) is an AI-native student information system for innovative schools, covering enrollment, compliance and state reporting, attendance and student success. Its partner API, hosted at api.teachwithscout.com, exposes IMS OneRoster 1.1 and 1.2 rostering reads, daily attendance recording, enrollment invitations, a multi-step enrollment submission flow, master agreement uploads and staff associations, authenticated with OAuth 2.0 client-credentials tokens scoped per integration and district. Scout is backed by Y Combinator.
image: https://www.scoutforschools.com/opengraph-image.png?opengraph-image.22_y2ym-rzrp8.png
json_schemas:
- name: DailyAttendanceBulkResult
  property_count: 2
  slug: scoutforschools-com-daily-attendance-bulk-result
- name: DailyAttendanceDayList
  property_count: 1
  slug: scoutforschools-com-daily-attendance-day-list
- name: DailyAttendanceRecord
  property_count: 5
  slug: scoutforschools-com-daily-attendance-record
- name: DailyAttendanceResult
  property_count: 4
  slug: scoutforschools-com-daily-attendance-result
- name: VendorEnrollmentSubmissionData
  property_count: 17
  slug: scoutforschools-com-vendor-enrollment-submission-data
- name: VendorEnrollmentSubmissionOptions
  property_count: 4
  slug: scoutforschools-com-vendor-enrollment-submission-options
jsonld:
- class_count: 7
  name: Scoutforschools Com Context
  property_count: 34
  slug: scoutforschools-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at docs.scoutforschools.com over streamable HTTP; 3 tools listed.
  name: Scout documentation MCP server
  slug: scout-documentation-mcp-server
modified: '2026-12-23'
name: Scout
nav: Providers
network: true
overview: 'Scout publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Access tokens API, Attendance API, Enrollment invitations API, and 5 more. Tagged areas include Company, Education, K-12, Student Information System, and OneRoster.


  The Scout catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Scout''s developer surface includes changelog, authentication, documentation, API reference, engineering blog, support, and 30 more developer resources.'
plans:
- name: Scout Plans Pricing
  plan_count: 0
  slug: scoutforschools-com-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 0
  name: Scout Rate Limits
  slug: scoutforschools-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Scout API Rules
  rule_count: 61
  severity_counts:
    error: 50
    hint: 0
    info: 2
    warn: 9
  slug: scoutforschools-com-rules
scopes:
- name: Scout Scopes
  scope_count: 21
  slug: scoutforschools-com-scopes
  summary_line: 21 scopes · client_credentials
score:
  band: developing
  composite: 40.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.68
      facet: regulatory
      mean: 18.4
      score: 36.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 38.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.73
  coverage:
    artifact_dirs: 29
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 23.4
    contract_governance: 22.0
    contract_quality: 59.0
    developer_ergonomics: 36.6
    discoverability: 75.0
    operational_transparency: 14.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 3
      marker_coverage: 100.0
      total: 8
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 36.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Scout Authentication
  slug: scoutforschools-com-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Scout Domain Security
  slug: scoutforschools-com-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: Scout Trust Center
  slug: scoutforschools-com-trust-center
  summary_line: trust center published
skill_count: 3
skills:
- name: scoutforschools-com-roster-sync-oneroster
  slug: scoutforschools-com-roster-sync-oneroster
  url: https://artifacts.apis.io/scoutforschools-com/skills/scoutforschools-com-roster-sync-oneroster.md
- name: scoutforschools-com-submit-enrollment
  slug: scoutforschools-com-submit-enrollment
  url: https://artifacts.apis.io/scoutforschools-com/skills/scoutforschools-com-submit-enrollment.md
- name: scoutforschools-com-sync-daily-attendance
  slug: scoutforschools-com-sync-daily-attendance
  url: https://artifacts.apis.io/scoutforschools-com/skills/scoutforschools-com-sync-daily-attendance.md
slug: scoutforschools-com
tags:
- Company
- Education
- K-12
- Student Information System
- OneRoster
- Rostering
- Enrollment
- Attendance
website: https://www.scoutforschools.com/
---
