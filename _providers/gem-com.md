---
access_model:
  confidence: medium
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
  - security
  trial: false
  try_now: true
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
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 53.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 21
  human_in_the_loop: 0
  name: Gem Agentic Access
  operation_count: 46
  slug: gem-com-agentic-access
  summary_line: 46 operations · 21 acting
api_count: 1
apis:
- description: Next-generation, AI-native applicant tracking system that unifies pipeline management, application review, and interviewer workflows.
  name: Gem ATS
  slug: ats
- description: Talent CRM for sourcing, nurturing, and re-engaging passive and past candidates with multi-step outreach sequences and analytics.
  name: Gem Recruiting CRM
  slug: recruiting-crm
- description: Agentic sourcing product that finds and reaches out to candidates across sourcing sites and proprietary signals.
  name: Gem AI Outbound Sourcing
  slug: ai-outbound-sourcing
- description: Interview scheduling product that coordinates candidate and interviewer calendars and integrates with CodeSignal and other assessment partners.
  name: Gem Scheduling
  slug: scheduling
- description: Recruiting analytics product covering top-of-funnel sourcing through hire, with team, pipeline, source, and DEI reporting.
  name: Gem Full-Funnel Analytics
  slug: full-funnel-analytics
- description: Talent marketing module for landing pages, recruiting events, and candidate nurture campaigns.
  name: Gem Talent Marketing
  slug: talent-marketing
- description: Agentic AI worker that screens inbound applications against job criteria and routes qualified candidates into the hiring pipeline.
  name: Gem AI Application Review
  slug: ai-application-review
- description: Agentic AI worker that re-surfaces past applicants and silver-medalists against open requisitions.
  name: Gem AI Talent Rediscovery
  slug: ai-talent-rediscovery
- description: Browser extension that lets recruiters source candidates from LinkedIn and other sites, capture contact data, and push prospects into Gem sequences and the Gem CRM.
  name: Gem Chrome Extension
  slug: chrome-extension
- description: Integrations directory covering ATS, sourcing sites, productivity, HRIS & onboarding, scheduling, background checks, candidate assessments, job advertising, job boards & distribution, and interviewing
  name: Gem Integrations Marketplace
  slug: integrations-marketplace
- baseURL: https://api.gem.com/v0
  baseurl_source: declared
  description: Operations on candidate events
  name: Gem Candidate Events API
  slug: gem-com-candidate-events-api
- baseURL: https://api.gem.com/v0
  baseurl_source: declared
  description: Operations on candidate notes
  name: Gem Candidate Notes API
  slug: gem-com-candidate-notes-api
- baseURL: https://api.gem.com/v0
  baseurl_source: declared
  description: Operations on resumes uploaded for candidates
  name: Gem Candidate Uploaded Resumes API
  slug: gem-com-candidate-uploaded-resumes-api
- baseURL: https://api.gem.com/v0
  baseurl_source: declared
  description: Operations on candidate objects
  name: Gem Candidates API
  slug: gem-com-candidates-api
- baseURL: https://api.gem.com/v0
  baseurl_source: declared
  description: Operations on options in `single_select` and `multiple_select` custom fields. Options cannot be deleted and only can be hidden.
  name: Gem Custom Field Options API
  slug: gem-com-custom-field-options-api
- baseURL: https://api.gem.com/v0
  baseurl_source: declared
  description: Operations on custom fields. Custom fields cannot be removed and only can be hidden. Mutations on the custom field values associated with candidates are performed on the Candidates endpoint.
  name: Gem Custom Fields API
  slug: gem-com-custom-fields-api
- baseURL: https://api.gem.com/v0
  baseurl_source: declared
  description: Operations related to data exports
  name: Gem Data Export API
  slug: gem-com-data-export-api
- baseURL: https://api.gem.com/v0
  baseurl_source: declared
  description: Operations on note objects
  name: Gem Notes API
  slug: gem-com-notes-api
- baseURL: https://api.gem.com/v0
  baseurl_source: declared
  description: Operations on managing candidates in a project
  name: Gem Project and Candidates Membership API
  slug: gem-com-project-and-candidates-membership-api
- baseURL: https://api.gem.com/v0
  baseurl_source: declared
  description: Operations on options in `single_select` and `multiple_select` project fields. Options cannot be deleted and only can be hidden.
  name: Gem Project Field Options API
  slug: gem-com-project-field-options-api
- baseURL: https://api.gem.com/v0
  baseurl_source: declared
  description: 'Manage project field options across all types, including `single_select`, `multiple_select`, and `text`. Supports adding or removing option values to/from project fields, facilitating dynamic updates '
  name: Gem Project Field Options Associations API
  slug: gem-com-project-field-options-associations-api
- baseURL: https://api.gem.com/v0
  baseurl_source: declared
  description: Operations on project fields. Project fields cannot be removed and can only be hidden. Mutations on the field values associated with projects are performed on the Projects endpoint.
  name: Gem Project Fields API
  slug: gem-com-project-fields-api
- baseURL: https://api.gem.com/v0
  baseurl_source: declared
  description: Operations on project objects
  name: Gem Projects API
  slug: gem-com-projects-api
- baseURL: https://api.gem.com/v0
  baseurl_source: declared
  description: Operations on sequence objects
  name: Gem Sequences API
  slug: gem-com-sequences-api
- baseURL: https://api.gem.com/v0
  baseurl_source: declared
  description: Operations on user objects
  name: Gem Users API
  slug: gem-com-users-api
artifact_total: 70
asyncapis:
- description: ''
  name: Gem Com Webhooks
  slug: gem-com-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/gem-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/gem-com/asyncapi/gem-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/gem-com-webhooks.yml
- group: operate
  href: https://artifacts.apis.io/gem-com/changelog/gem-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/gem-com-changelog.yml
- group: agent
  href: https://artifacts.apis.io/gem-com/agentic-access/gem-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/gem-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/gem-com/rules/gem-com-rules.yml
  title: ''
  type: Spectral
  url: rules/gem-com-rules.yml
- group: design
  href: https://artifacts.apis.io/gem-com/json-ld/gem-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/gem-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/gem-com/vocabulary/gem-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/gem-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/gem-com/data-model/gem-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/gem-com-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.gem.com/compliance/security
- group: design
  href: https://artifacts.apis.io/gem-com/errors/gem-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/gem-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/gem-com/conformance/gem-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gem-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/gem-com/llms/gem-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gem-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/gem-com/mcp/gem-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/gem-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/gem-com/well-known/gem-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gem-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/gem-com/hosts/gem-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gem-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/gem-com/integrations/gem-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/gem-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/gem-com/vendors/gem-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gem-com-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://help.gem.com/
- group: auth
  title: ''
  type: Security
  url: https://www.gem.com/security
- group: operate
  title: ''
  type: ChangeLog
  url: https://help.gem.com/whats-new
- group: auth
  href: https://artifacts.apis.io/gem-com/authentication/gem-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/gem-com-authentication.yml
- group: commercial
  href: https://artifacts.apis.io/gem-com/plans/gem-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/gem-com-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/gem-com/rate-limits/gem-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/gem-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/gem-com/finops/gem-com-finops.yml
  title: ''
  type: FinOps
  url: finops/gem-com-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.gem.com/blog
- group: auth
  href: https://artifacts.apis.io/gem-com/security/gem-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/gem-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/gem-com/security/gem-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/gem-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/gem-com/security/gem-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gem-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.gem.com
- group: docs
  title: ''
  type: Documentation
  url: https://api.gem.com/v0/reference
- group: docs
  title: ''
  type: APIReference
  url: https://api.gem.com/v0/reference
- group: build
  title: ''
  type: Integrations
  url: https://integrations.gem.com/gem
- group: operate
  title: ''
  type: Help
  url: https://help.gem.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://help.gem.com
- group: learn
  title: ''
  type: Academy
  url: https://academy.gem.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.gem.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.gem.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.gem.com/privacy
- group: operate
  title: ''
  type: Status
  url: https://status.gem.com
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/gem-software/
- group: other
  href: https://artifacts.apis.io/gem-com/compliance/gem-com-compliance.yml
  title: ''
  type: Attestations
  url: compliance/gem-com-compliance.yml
coverage:
  checked: '2026-12-09'
  detail: API documentation at https://api.gem.com/v0/reference is HTML rendered via JavaScript with no machine‑readable OpenAPI spec.
  evidence:
  - status: 403
    url: https://api.gem.com/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-05-23'
description: Gem is an AI-first recruiting platform that bundles a next-generation ATS, recruiting CRM, AI outbound sourcing, scheduling, talent marketing, application review, and talent rediscovery into a single agentic AI hiring system used by more than 1,200 talent acquisition teams. Gem ships a Chrome extension for sourcing, a public REST API (v0) documented at api.gem.com/v0/reference, an integrations marketplace at integrations.gem.com/gem covering ATS, HRIS, scheduling, assessments, background checks, and job distribution, plus a status page and academy.
finops:
- has_sources: false
  method: generated
  name: Gem Finops
  primary_unit: ''
  service_category: API
  slug: gem-com-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/gem-com.png
json_schemas:
- name: CandidateCreation
  property_count: 18
  slug: gem-com-candidate-creation
- name: CandidateEvent
  property_count: 11
  slug: gem-com-candidate-event
- name: CandidateEvent1
  property_count: 10
  slug: gem-com-candidate-event1
- name: Candidate
  property_count: 24
  slug: gem-com-candidate
- name: CandidateUpdate
  property_count: 12
  slug: gem-com-candidate-update
- name: CustomFieldCreation
  property_count: 5
  slug: gem-com-custom-field-creation
- name: CustomFieldOptionCreation
  property_count: 1
  slug: gem-com-custom-field-option-creation
- name: CustomFieldOption
  property_count: 3
  slug: gem-com-custom-field-option
- name: CustomFieldOptionUpdate
  property_count: 1
  slug: gem-com-custom-field-option-update
- name: CustomField
  property_count: 8
  slug: gem-com-custom-field
- name: DataExport
  property_count: 3
  slug: gem-com-data-export
- name: Note
  property_count: 6
  slug: gem-com-note
- name: Note1
  property_count: 4
  slug: gem-com-note1
- name: ProjectCandidateLogResponse
  property_count: 4
  slug: gem-com-project-candidate-log-response
- name: ProjectCandidateMembership
  property_count: 2
  slug: gem-com-project-candidate-membership
- name: ProjectCandidateMembershipUpdate
  property_count: 2
  slug: gem-com-project-candidate-membership-update
- name: ProjectFieldCreation
  property_count: 4
  slug: gem-com-project-field-creation
- name: ProjectFieldOptionAssoc
  property_count: 6
  slug: gem-com-project-field-option-assoc
- name: ProjectFieldOptionCreation
  property_count: 1
  slug: gem-com-project-field-option-creation
- name: ProjectFieldOptionManagement
  property_count: 4
  slug: gem-com-project-field-option-management
- name: ProjectFieldOptionResponse
  property_count: 3
  slug: gem-com-project-field-option-response
- name: ProjectFieldOptionUpdate
  property_count: 1
  slug: gem-com-project-field-option-update
- name: ProjectFieldResponse
  property_count: 7
  slug: gem-com-project-field-response
- name: ProjectFieldUpdate
  property_count: 3
  slug: gem-com-project-field-update
- name: Project
  property_count: 10
  slug: gem-com-project
- name: SequenceResponse
  property_count: 4
  slug: gem-com-sequence-response
- name: UploadedResumeCreation
  property_count: 1
  slug: gem-com-uploaded-resume-creation
- name: UploadedResume
  property_count: 6
  slug: gem-com-uploaded-resume
- name: User
  property_count: 3
  slug: gem-com-user
jsonld:
- class_count: 45
  name: Gem Com Context
  property_count: 100
  slug: gem-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.gem.com over HTTP.
  name: Gem MCP Server
  slug: gem-com
modified: '2026-10-06'
name: Gem
nav: Providers
network: true
overview: 'Gem publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 25 APIs, including Candidate Events API, Candidate Notes API, Candidate Uploaded Resumes API, and 22 more. Tagged areas include Recruiting CRM, Applicant Tracking, Sourcing, Talent Marketing, and AI Agents.


  The Gem catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Gem''s developer surface includes changelog, support, authentication, engineering blog, documentation, API reference, academy / training, and 34 more developer resources.'
plans:
- name: Gem Plans Pricing
  plan_count: 1
  slug: gem-com-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 2
  name: Gem Rate Limits
  slug: gem-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: Gem API Rules
  rule_count: 54
  severity_counts:
    error: 49
    hint: 0
    info: 2
    warn: 3
  slug: gem-com-rules
score:
  band: developing
  composite: 54.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.52
      facet: regulatory
      mean: 18.8
      score: 35.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.01
  coverage:
    artifact_dirs: 29
    catalog_earned: 66.8
    catalog_earned_first_party: 0.0
    catalog_gap: 48.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 22.0
    contract_quality: 75.5
    developer_ergonomics: 45.9
    discoverability: 75.0
    operational_transparency: 35.7
  previous_composite: 54.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 15
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 35.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/gem-com/gem-com-2026-06-20T181713.png
security:
- kind: authentication
  name: Gem Authentication
  slug: gem-com-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Gem Domain Security
  slug: gem-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Gem Vulnerability Disclosure
  slug: gem-com-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Gem Trust Center
  slug: gem-com-trust-center
  summary_line: SOC 2, ISO 27001, ISO 27017, ISO 27018, PCI DSS, HIPAA, GDPR
skill_count: 4
skills:
- name: gem-com-candidate-events-create-retrieve-delete
  slug: gem-com-candidate-events-create-retrieve-delete
  url: https://artifacts.apis.io/gem-com/skills/gem-com-candidate-events-create-retrieve-delete.md
- name: gem-com-create-and-retrieve-candidate
  slug: gem-com-create-and-retrieve-candidate
  url: https://artifacts.apis.io/gem-com/skills/gem-com-create-and-retrieve-candidate.md
- name: gem-com-note-lifecycle
  slug: gem-com-note-lifecycle
  url: https://artifacts.apis.io/gem-com/skills/gem-com-note-lifecycle.md
- name: gem-com-upload-candidate-resumes
  slug: gem-com-upload-candidate-resumes
  url: https://artifacts.apis.io/gem-com/skills/gem-com-upload-candidate-resumes.md
slug: gem-com
tags:
- Recruiting CRM
- Applicant Tracking
- Sourcing
- Talent Marketing
- AI Agents
- Human Resources
- Recruiting
website: https://www.gem.com
---
