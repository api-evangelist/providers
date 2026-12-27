---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: listed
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 56.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 49
  human_in_the_loop: 0
  name: JobMojito Agentic Access
  operation_count: 82
  slug: jobmojito-com-agentic-access
  summary_line: 82 operations · 49 acting
api_count: 1
apis:
- baseURL: https://cool.jobmojito.com/functions/v1
  baseurl_source: declared
  description: Account administration — invite team/coaching users, manage sub-merchants and avatar templates.
  name: JobMojito Admin API
  slug: jobmojito-com-admin-api
- baseURL: https://cool.jobmojito.com/functions/v1
  baseurl_source: declared
  description: List and manage candidates.
  name: JobMojito Candidates API
  slug: jobmojito-com-candidates-api
- baseURL: https://cool.jobmojito.com/functions/v1
  baseurl_source: declared
  description: Directories (pages) of the coaching portal catalogue that group coaching sessions and carry custom content pages.
  name: JobMojito Coaching catalogue API
  slug: jobmojito-com-coaching-catalogue-api
- baseURL: https://cool.jobmojito.com/functions/v1
  baseurl_source: declared
  description: Ask candidates for documents (certificates, IDs, references), follow them up and mark them reviewed.
  name: JobMojito Document requests API
  slug: jobmojito-com-document-requests-api
- baseURL: https://cool.jobmojito.com/functions/v1
  baseurl_source: declared
  description: Send feature requests to the product team and report technical issues to support.
  name: JobMojito Feedback API
  slug: jobmojito-com-feedback-api
- baseURL: https://cool.jobmojito.com/functions/v1
  baseurl_source: declared
  description: Create, configure and manage interview / coaching / assessment definitions.
  name: JobMojito Interviews API
  slug: jobmojito-com-interviews-api
- baseURL: https://cool.jobmojito.com/functions/v1
  baseurl_source: declared
  description: Upload documents used to generate knowledge-base interviews.
  name: JobMojito Knowledge base API
  slug: jobmojito-com-knowledge-base-api
- baseURL: https://cool.jobmojito.com/functions/v1
  baseurl_source: declared
  description: 'A position''s hiring process: its steps and their settings, meeting slots, and copies of positions and interviews.'
  name: JobMojito Positions API
  slug: jobmojito-com-positions-api
- baseURL: https://cool.jobmojito.com/functions/v1
  baseurl_source: declared
  description: The Reasons API from JobMojito — 3 operation(s) for reasons.
  name: JobMojito Reasons API
  slug: jobmojito-com-reasons-api
- baseURL: https://cool.jobmojito.com/functions/v1
  baseurl_source: declared
  description: 'Custom reports: read the catalogue of datasets, build a report definition, check it, save it and run it.'
  name: JobMojito Reports API
  slug: jobmojito-com-reports-api
- baseURL: https://cool.jobmojito.com/functions/v1
  baseurl_source: declared
  description: Interview results, transcripts, reports, re-attempt requests and analytics.
  name: JobMojito Results API
  slug: jobmojito-com-results-api
- baseURL: https://cool.jobmojito.com/functions/v1
  baseurl_source: declared
  description: Pre-screen candidates from resumes and forms.
  name: JobMojito Resume & Form verification API
  slug: jobmojito-com-resume-form-verification-api
- baseURL: https://cool.jobmojito.com/functions/v1
  baseurl_source: declared
  description: Follow-up tasks for the hiring team, about a candidate, an application or a position.
  name: JobMojito Tasks API
  slug: jobmojito-com-tasks-api
artifact_total: 32
asyncapis:
- description: ''
  name: Jobmojito Com Webhooks
  slug: jobmojito-com-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/jobmojito-com/agentic-access/jobmojito-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/jobmojito-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/jobmojito-com/plans/jobmojito-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/jobmojito-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/jobmojito-com/rules/jobmojito-com-rules.yml
  title: ''
  type: Spectral
  url: rules/jobmojito-com-rules.yml
- group: design
  href: https://artifacts.apis.io/jobmojito-com/json-ld/jobmojito-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/jobmojito-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/jobmojito-com/vocabulary/jobmojito-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/jobmojito-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/jobmojito-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/jobmojito-com/asyncapi/jobmojito-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/jobmojito-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/jobmojito-com/data-model/jobmojito-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/jobmojito-com-data-model.yml
- group: start
  href: https://artifacts.apis.io/jobmojito-com/sandbox/jobmojito-com-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/jobmojito-com-sandbox.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.jobmojito.com/
- group: auth
  href: https://artifacts.apis.io/jobmojito-com/authentication/jobmojito-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/jobmojito-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/jobmojito-com/lifecycle/jobmojito-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/jobmojito-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/jobmojito-com/errors/jobmojito-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/jobmojito-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/jobmojito-com/conformance/jobmojito-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/jobmojito-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/jobmojito-com/llms/jobmojito-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/jobmojito-com-llms.txt
- group: other
  href: https://artifacts.apis.io/jobmojito-com/a2a/jobmojito-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/jobmojito-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/jobmojito-com/mcp/jobmojito-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/jobmojito-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/jobmojito-com/well-known/jobmojito-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/jobmojito-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/jobmojito-com/hosts/jobmojito-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/jobmojito-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/jobmojito-com/vendors/jobmojito-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/jobmojito-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://jobmojito.com/terms_of_service
- group: operate
  title: ''
  type: Support
  url: https://help.jobmojito.com
- group: operate
  title: ''
  type: StatusPage
  url: https://status.jobmojito.com
- group: build
  title: ''
  type: SDKs
  url: https://jobmojito.com/coaching/libraries
- group: operate
  title: ''
  type: Roadmap
  url: https://feedback.jobmojito.com/roadmap/main
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://jobmojito.com/privacy_policy
- group: commercial
  title: ''
  type: Pricing
  url: https://jobmojito.com/interview/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://developer.jobmojito.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.jobmojito.com\
- group: docs
  title: ''
  type: APIReference
  url: https://developer.jobmojito.com/llms.txt
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/JobMojito
- group: auth
  href: https://artifacts.apis.io/jobmojito-com/security/jobmojito-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/jobmojito-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/jobmojito-com/security/jobmojito-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jobmojito-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://jobmojito.com/
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://developer.jobmojito.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://developer.jobmojito.com/.well-known/skills/index.json
created: '2026-11-12'
description: JobMojito provides an AI-driven interview platform that offers real-time avatar and voice interviews across 32 languages. It enables recruiters to automate candidate screening, integrate with ATS systems via APIs and webhooks, and customize interview flows. The service includes features such as API & webhooks, MCP integration, white‑label avatars, credit‑based pricing, and compliance tools, targeting enterprises, recruitment agencies, and assessment providers.
image: https://jobmojito.com/og-jobmojito.com.png
json_schemas:
- name: JobInterviewCreateForCandidateWithTokenRequest
  property_count: 45
  slug: jobmojito-com-job-interview-create-for-candidate-with-token-request
- name: JobInterviewCreateFromArrayRequest
  property_count: 50
  slug: jobmojito-com-job-interview-create-from-array-request
- name: JobInterviewCreateRequest
  property_count: 54
  slug: jobmojito-com-job-interview-create-request
- name: JobInterviewGetResponse
  property_count: 63
  slug: jobmojito-com-job-interview-get-response
- name: JobInterviewUpdateRequest
  property_count: 49
  slug: jobmojito-com-job-interview-update-request
- name: PersonaCreateRequest
  property_count: 32
  slug: jobmojito-com-persona-create-request
jsonld:
- class_count: 120
  name: Jobmojito Com Context
  property_count: 493
  slug: jobmojito-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at cool.jobmojito.com requiring an API key.
  name: JobMojito MCP Server
  slug: jobmojito-com-mcp-yml
modified: '2026-11-12'
name: JobMojito
nav: Providers
network: true
overview: 'JobMojito publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Admin API, Candidates API, Coaching catalogue API, and 10 more. Tagged areas include Artificial Intelligence, Interview, Recruiting, Software-as-a-Service, and Hiring.


  The JobMojito catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  JobMojito''s developer surface includes sandbox, authentication, support, pricing, documentation, API reference, and 30 more developer resources.'
plans:
- name: JobMojito Plans Pricing
  plan_count: 7
  slug: jobmojito-com-plans-pricing
random_paper: 17
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: JobMojito API Rules
  rule_count: 60
  severity_counts:
    error: 48
    hint: 0
    info: 1
    warn: 11
  slug: jobmojito-com-rules
score:
  band: strong
  composite: 65.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.31
      facet: regulatory
      mean: 15.1
      score: 23.8
      weight: 0.15
    - against: peer mean
      contribution: 8.18
      facet: upsert
      mean: 7.06
      score: 88.9
      weight: 0.1
    base: 55.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 65.15
  coverage:
    artifact_dirs: 27
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 22.0
    contract_quality: 72.6
    developer_ergonomics: 52.9
    discoverability: 75.0
    operational_transparency: 31.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 65.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 7.7
      total: 13
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 88.9
screenshot: https://apis.io/screenshots/jobmojito-com/jobmojito-com-2026-12-08T221919.png
security:
- kind: authentication
  name: JobMojito Authentication
  slug: jobmojito-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: JobMojito Domain Security
  slug: jobmojito-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: JobMojito Trust Center
  slug: jobmojito-com-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
skill_count: 4
skills:
- name: jobmojito-com-create-interview-with-url
  slug: jobmojito-com-create-interview-with-url
  url: https://artifacts.apis.io/jobmojito-com/skills/jobmojito-com-create-interview-with-url.md
- name: jobmojito-com-generate-interview-report
  slug: jobmojito-com-generate-interview-report
  url: https://artifacts.apis.io/jobmojito-com/skills/jobmojito-com-generate-interview-report.md
- name: jobmojito-com-merge-candidates
  slug: jobmojito-com-merge-candidates
  url: https://artifacts.apis.io/jobmojito-com/skills/jobmojito-com-merge-candidates.md
- name: jobmojito-com-set-position-workflow
  slug: jobmojito-com-set-position-workflow
  url: https://artifacts.apis.io/jobmojito-com/skills/jobmojito-com-set-position-workflow.md
slug: jobmojito-com
tags:
- Artificial Intelligence
- Interview
- Recruiting
- Software-as-a-Service
- Hiring
website: https://jobmojito.com/
---
