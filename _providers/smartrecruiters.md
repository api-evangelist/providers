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
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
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
    pagination_ratio: partial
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
  score: 23.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: SmartRecruiters Agentic Access
  operation_count: 19
  slug: smartrecruiters-agentic-access
  summary_line: 19 operations · 7 acting
api_count: 3
apis:
- description: The Application API enables integration of the full candidate application including screening questions, and allows new applications to be submitted through partner systems and career sites.
  name: SmartRecruiters Application API
  slug: application-api
- description: The Assessment API allows customers to order assessment services available through the SmartRecruiters Marketplace and allows partners to interface with the marketplace to provide and manage assessmen
  name: SmartRecruiters Assessment API
  slug: assessment-api
- description: The Interview API provides self-scheduling capabilities and interview template management for streamlining the interview process between recruiters and candidates.
  name: SmartRecruiters Interview API
  slug: interview-api
- description: The Reporting API provides access to custom reports in CSV format, enabling analytics and data export capabilities for HR metrics and recruiting performance.
  name: SmartRecruiters Reporting API
  slug: reporting-api
- description: The Job Board API enables job board partners to integrate SmartRecruiters job postings directly into their platforms with real-time synchronization.
  name: SmartRecruiters Job Board API
  slug: job-board-api
- baseURL: https://api.smartrecruiters.com
  baseurl_source: declared
  description: The Applications API from SmartRecruiters — 3 operation(s) for applications.
  name: SmartRecruiters Applications API
  slug: smartrecruiters-applications-api
- baseURL: https://api.smartrecruiters.com
  baseurl_source: declared
  description: The Jobs API from SmartRecruiters — 5 operation(s) for jobs.
  name: SmartRecruiters Jobs API
  slug: smartrecruiters-jobs-api
- baseURL: https://api.smartrecruiters.com
  baseurl_source: declared
  description: The Postings API from SmartRecruiters — 2 operation(s) for postings.
  name: SmartRecruiters Postings API
  slug: smartrecruiters-postings-api
- baseURL: https://api.smartrecruiters.com
  baseurl_source: declared
  description: The Teams API from SmartRecruiters — 1 operation(s) for teams.
  name: SmartRecruiters Teams API
  slug: smartrecruiters-teams-api
- baseURL: https://api.smartrecruiters.com
  baseurl_source: declared
  description: The Candidates API from SmartRecruiters, for candidates.
  name: SmartRecruiters Candidates API
  slug: smartrecruiters-candidates-api
artifact_total: 78
collections:
- collection_type: open
  name: SmartRecruiters Candidate Applications API
  slug: open-smartrecruiters-applications-api
- collection_type: open
  name: SmartRecruiters Candidate Applications Candidates API
  slug: open-smartrecruiters-candidates-api
- collection_type: open
  name: SmartRecruiters Candidate API
  slug: open-smartrecruiters-candidates
- collection_type: open
  name: SmartRecruiters Candidate Applications Documents API
  slug: open-smartrecruiters-documents-api
- collection_type: open
  name: SmartRecruiters Candidate Applications Jobs API
  slug: open-smartrecruiters-jobs-api
- collection_type: open
  name: SmartRecruiters Job API
  slug: open-smartrecruiters-jobs
- collection_type: open
  name: SmartRecruiters Candidate Applications Messages API
  slug: open-smartrecruiters-messages-api
- collection_type: open
  name: SmartRecruiters Posting API
  slug: open-smartrecruiters-posting
- collection_type: open
  name: SmartRecruiters Candidate Applications Postings API
  slug: open-smartrecruiters-postings-api
- collection_type: open
  name: SmartRecruiters Candidate Applications Teams API
  slug: open-smartrecruiters-teams-api
common:
- group: agent
  href: https://artifacts.apis.io/smartrecruiters/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://developers.smartrecruiters.com/docs/terms
- group: docs
  title: ''
  type: APIReference
  url: https://developers.smartrecruiters.com/reference/apply-api
- group: design
  href: https://artifacts.apis.io/smartrecruiters/rules/smartrecruiters-rules.yml
  title: ''
  type: Spectral
  url: rules/smartrecruiters-rules.yml
- group: design
  href: https://artifacts.apis.io/smartrecruiters/rules/smartrecruiters-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/smartrecruiters-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/smartrecruiters/json-ld/smartrecruiters-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/smartrecruiters-context.jsonld
- group: design
  href: https://artifacts.apis.io/smartrecruiters/vocabulary/smartrecruiters-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/smartrecruiters-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/smartrecruiters/data-model/smartrecruiters-data-model.yml
  title: ''
  type: DataModel
  url: data-model/smartrecruiters-data-model.yml
- group: design
  href: https://artifacts.apis.io/smartrecruiters/conventions/smartrecruiters-conventions.yml
  title: ''
  type: Conventions
  url: conventions/smartrecruiters-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.smartrecruiters.com/
- group: operate
  href: https://artifacts.apis.io/smartrecruiters/lifecycle/smartrecruiters-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/smartrecruiters-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/smartrecruiters/lifecycle/smartrecruiters-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/smartrecruiters-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/smartrecruiters/errors/smartrecruiters-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/smartrecruiters-problem-types.yml
- group: design
  href: https://artifacts.apis.io/smartrecruiters/conformance/smartrecruiters-conformance.yml
  title: ''
  type: Conformance
  url: conformance/smartrecruiters-conformance.yml
- group: agent
  href: https://artifacts.apis.io/smartrecruiters/llms/smartrecruiters-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/smartrecruiters-llms.txt
- group: other
  href: https://artifacts.apis.io/smartrecruiters/hosts/smartrecruiters-hosts.yml
  title: ''
  type: Hosts
  url: hosts/smartrecruiters-hosts.yml
- group: build
  href: https://artifacts.apis.io/smartrecruiters/integrations/smartrecruiters-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/smartrecruiters-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/smartrecruiters/vendors/smartrecruiters-vendors.yml
  title: ''
  type: Vendors
  url: vendors/smartrecruiters-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.smartrecruiters.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.smartrecruiters.com/pricing/
- group: company
  title: ''
  type: Newsroom
  url: https://www.smartrecruiters.com/about-us/news/
- group: start
  title: ''
  type: Login
  url: https://www.smartrecruiters.com/account/sign-in
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.smartrecruiters.com/docs/partners-getting-started
- group: commercial
  href: https://artifacts.apis.io/smartrecruiters/plans/smartrecruiters-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/smartrecruiters-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/smartrecruiters/rate-limits/smartrecruiters-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/smartrecruiters-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/smartrecruiters/finops/smartrecruiters-finops.yml
  title: ''
  type: FinOps
  url: finops/smartrecruiters-finops.yml
- group: other
  href: https://artifacts.apis.io/smartrecruiters/capabilities/smartrecruiters-capability-edges.yml
  title: SmartRecruiters Business Capability Map
  type: CapabilityMap
  url: capabilities/smartrecruiters-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/smartrecruiters/agentic-access/smartrecruiters-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/smartrecruiters-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/smartrecruiters/security/smartrecruiters-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/smartrecruiters-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/smartrecruiters/security/smartrecruiters-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/smartrecruiters-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/smartrecruiters/authentication/smartrecruiters-authentication.yml
  title: ''
  type: Authentication
  url: authentication/smartrecruiters-authentication.yml
- group: auth
  href: https://artifacts.apis.io/smartrecruiters/scopes/smartrecruiters-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/smartrecruiters-scopes.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/smartrecruiters
- group: company
  title: ''
  type: Website
  url: https://www.smartrecruiters.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.smartrecruiters.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.smartrecruiters.com/docs/the-smartrecruiters-platform
- group: auth
  title: ''
  type: Authentication
  url: https://developers.smartrecruiters.com/docs/authentication
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/smartrecruiters
- group: company
  title: ''
  type: Blog
  url: https://www.smartrecruiters.com/blog/
- group: other
  title: ''
  type: Marketplace
  url: https://www.smartrecruiters.com/marketplace/
- group: agent
  title: ''
  type: LlmsText
  url: https://developers.smartrecruiters.com/llms.txt
- group: other
  href: https://artifacts.apis.io/smartrecruiters/compliance/smartrecruiters-compliance.yml
  title: ''
  type: Attestations
  url: compliance/smartrecruiters-compliance.yml
coverage:
  checked: '2026-12-11'
  detail: Developers site provides only a Swagger iframe linking to external docs that do not serve an OpenAPI file.
  evidence:
  - status: 200
    url: https://developers.smartrecruiters.com/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2025-01-07'
description: SmartRecruiters is a talent acquisition platform that provides a comprehensive suite of APIs for recruiting, hiring, and workforce management. The platform enables organizations to manage job postings, candidate applications, assessments, interviews, and offers through a unified REST API ecosystem. It connects companies with candidates at scale, offering tools for job posting, candidate tracking, interview scheduling, assessments, reporting, and integration with partner job boards, all accessible via a robust set of RESTful endpoints.
examples:
- key_count: 2
  name: SmartRecruiters List Postings Example
  slug: smartrecruiters-list-postings-example
- key_count: 2
  name: SmartRecruiters Submit Application Example
  slug: smartrecruiters-submit-application-example
finops:
- has_sources: true
  method: generated
  name: SmartRecruiters Finops
  primary_unit: ''
  service_category: Talent Acquisition / ATS
  slug: smartrecruiters-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/smartrecruiters.png
json_schemas:
- name: Answer
  property_count: 2
  slug: smartrecruiters-answer
- name: ApplicationResult
  property_count: 4
  slug: smartrecruiters-application-result
- name: Application
  property_count: 8
  slug: smartrecruiters-application
- name: ApplicationStatus
  property_count: 4
  slug: smartrecruiters-application-status
- name: ApplicationSubmission
  property_count: 8
  slug: smartrecruiters-application-submission
- name: ApplicationResult
  property_count: 4
  slug: smartrecruiters-applicationresult
- name: ApplicationStatus
  property_count: 4
  slug: smartrecruiters-applicationstatus
- name: ApplicationSubmission
  property_count: 8
  slug: smartrecruiters-applicationsubmission
- name: CandidateCreate
  property_count: 8
  slug: smartrecruiters-candidate-create
- name: CandidateListResult_2
  property_count: 4
  slug: smartrecruiters-candidate-list-result-2
- name: CandidateListResult
  property_count: 4
  slug: smartrecruiters-candidate-list-result
- name: SmartRecruiters Candidate
  property_count: 12
  slug: smartrecruiters-candidate
- name: CandidateUpdate
  property_count: 6
  slug: smartrecruiters-candidate-update
- name: CandidateCreate
  property_count: 8
  slug: smartrecruiters-candidatecreate
- name: CandidateListResult
  property_count: 4
  slug: smartrecruiters-candidatelistresult
- name: CandidateUpdate
  property_count: 6
  slug: smartrecruiters-candidateupdate
- name: CompanySummary
  property_count: 2
  slug: smartrecruiters-companysummary
- name: Department
  property_count: 2
  slug: smartrecruiters-department
- name: Document
  property_count: 6
  slug: smartrecruiters-document
- name: EmploymentType
  property_count: 2
  slug: smartrecruiters-employmenttype
- name: ExperienceLevel
  property_count: 2
  slug: smartrecruiters-experiencelevel
- name: Function
  property_count: 2
  slug: smartrecruiters-function
- name: Industry
  property_count: 2
  slug: smartrecruiters-industry
- name: JobCreate
  property_count: 9
  slug: smartrecruiters-job-create
- name: JobListResult
  property_count: 4
  slug: smartrecruiters-job-list-result
- name: SmartRecruiters Job
  property_count: 14
  slug: smartrecruiters-job
- name: JobUpdate
  property_count: 3
  slug: smartrecruiters-job-update
- name: JobCreate
  property_count: 9
  slug: smartrecruiters-jobcreate
- name: JobListResult
  property_count: 4
  slug: smartrecruiters-joblistresult
- name: JobUpdate
  property_count: 3
  slug: smartrecruiters-jobupdate
- name: Location
  property_count: 7
  slug: smartrecruiters-location
- name: Message
  property_count: 5
  slug: smartrecruiters-message
- name: PostingDetails
  property_count: 15
  slug: smartrecruiters-posting-details
- name: PostingListResult
  property_count: 4
  slug: smartrecruiters-posting-list-result
- name: Posting
  property_count: 12
  slug: smartrecruiters-posting
- name: PostingDetails
  property_count: 3
  slug: smartrecruiters-postingdetails
- name: PostingListResult
  property_count: 4
  slug: smartrecruiters-postinglistresult
- name: Question
  property_count: 5
  slug: smartrecruiters-question
- name: SourceDetails
  property_count: 3
  slug: smartrecruiters-sourcedetails
- name: TeamMember
  property_count: 4
  slug: smartrecruiters-team-member
- name: TeamMember
  property_count: 4
  slug: smartrecruiters-teammember
json_structures:
- name: SmartRecruiters Job Structure
  property_count: 0
  slug: smartrecruiters-job-structure
- name: SmartRecruiters Structure
  property_count: 0
  slug: smartrecruiters-structure
jsonld:
- class_count: 37
  name: Smartrecruiters Context
  property_count: 0
  slug: smartrecruiters-context
layout: provider
modified: '2026-05-19'
name: SmartRecruiters
nav: Providers
network: true
overview: 'SmartRecruiters publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Applications API, Jobs API, Postings API, and 7 more. Tagged areas include Human Resources, Recruiting, Talent Acquisition, Applicant Tracking, and HR Technology.


  The SmartRecruiters catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  SmartRecruiters'' developer surface includes API reference, pricing, getting-started guide, authentication, documentation, engineering blog, and 36 more developer resources.'
plans:
- name: SmartRecruiters Plans Pricing
  plan_count: 4
  slug: smartrecruiters-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 4
  name: SmartRecruiters Rate Limits
  slug: smartrecruiters-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: SmartRecruiters — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: smartrecruiters-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 51
  extends:
  - spectral:oas
  name: SmartRecruiters API Rules
  rule_count: 10
  severity_counts:
    error: 4
    hint: 0
    info: 0
    warn: 6
  slug: smartrecruiters-rules
scopes:
- name: SmartRecruiters Scopes
  scope_count: 4
  slug: smartrecruiters-scopes
  summary_line: 4 scopes · clientCredentials/authorizationCode
score:
  band: developing
  composite: 49.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.17
      facet: regulatory
      mean: 18.8
      score: 33.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.64
  coverage:
    artifact_dirs: 37
    catalog_earned: 72.0
    catalog_earned_first_party: 0.0
    catalog_gap: 43.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 31.8
    contract_quality: 68.9
    developer_ergonomics: 22.7
    discoverability: 80.4
    operational_transparency: 33.3
  previous_composite: 49.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 33.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/smartrecruiters/smartrecruiters-2026-06-20T194047.png
security:
- kind: authentication
  name: SmartRecruiters Authentication
  slug: smartrecruiters-authentication
  summary_line: apiKey/oauth2 · 3 schemes
- kind: domain-security
  name: SmartRecruiters Domain Security
  slug: smartrecruiters-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: SmartRecruiters Trust Center
  slug: smartrecruiters-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
skill_count: 2
skills:
- name: smartrecruiters-apply-and-check-status
  slug: smartrecruiters-apply-and-check-status
  url: https://artifacts.apis.io/smartrecruiters/skills/smartrecruiters-apply-and-check-status.md
- name: smartrecruiters-create-and-list-candidates
  slug: smartrecruiters-create-and-list-candidates
  url: https://artifacts.apis.io/smartrecruiters/skills/smartrecruiters-create-and-list-candidates.md
slug: smartrecruiters
tags:
- Human Resources
- Recruiting
- Talent Acquisition
- Applicant Tracking
- HR Technology
website: https://www.smartrecruiters.com/
---
