---
access_model:
  confidence: high
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: platform
    agentic_access: true
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: true
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: true
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 88.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Job Opportunities API Agentic Access
  operation_count: 20
  slug: jobopportunitiesapi-org-agentic-access
  summary_line: 20 operations · 1 acting
api_count: 5
apis:
- baseURL: https://api.jobopportunitiesapi.org
  baseurl_source: declared
  description: Read-only access to employer-direct job listings, companies and related data; POST is used only to send queries and request export packs, never to create or edit a job.
  name: Job Opportunities API
  phrasing_intents:
  - id: listCompanies
    intent: List employers with live roles
    question: Which employers have live roles on the job API?
  - id: getCompany
    intent: Get one employer
    question: What details are available for one employer?
  - id: lookupSponsor
    intent: Check if an employer is a sponsor
    question: Is this employer on a government sponsor register?
  - id: lookupSponsors
    intent: Check up to 100 employers for sponsor status
    question: Can I check several employers against sponsor registers in one call?
  phrasing_ops: 4
  slug: jobopportunitiesapi-org-main-api
- baseURL: https://api.jobopportunitiesapi.org
  baseurl_source: declared
  description: The Jobs API from jobopportunitiesapi-org, covering jobs.
  name: jobopportunitiesapi-org Jobs API
  phrasing_intents:
  - id: listChanges
    intent: Poll the job changes feed
    question: How do I get the latest job listings that were created, updated, withdrawn or delisted?
  - id: exportJobs
    intent: Export the full job corpus as NDJSON
    question: Can I download every job listing as a stream of JSON lines?
  - id: createExportPack
    intent: Queue a background export pack
    question: Can I export all jobs for one country in the background?
  - id: listExportPacks
    intent: List my background export packs
    question: Which country export packs have I queued or completed?
  - id: getExportPack
    intent: Check a background export pack's status
    question: Has my queued country export pack finished?
  - id: cancelExportPack
    intent: Cancel a queued or running export pack
    question: Can I cancel a background export pack before it finishes?
  - id: listJobs
    intent: List job listings
    question: What jobs are available in a given city?
  - id: listClosedJobs
    intent: List roles that have left their source
    question: Which roles have been closed on the job board?
  phrasing_ops: 14
  slug: jobopportunitiesapi-org-jobs-api
- baseURL: https://api.jobopportunitiesapi.org
  baseurl_source: declared
  description: The meta API from jobopportunitiesapi-org, covering meta.
  name: jobopportunitiesapi-org Meta API
  phrasing_intents:
  - id: getHelp
    intent: Read the API contract
    question: How do I read the API contract itself?
  - id: getMe
    intent: Check my key, plan and quota
    question: What plan and quota does my API key have?
  - id: getExportEstimate
    intent: Estimate rows a search would return
    question: How many rows would a search return without costing my quota?
  - id: getMyUsage
    intent: Get my request usage per day
    question: How many requests has my account served each day?
  - id: getFacets
    intent: List every filter value with its live count
    question: Which cities have the most live jobs?
  - id: getFreshness
    intent: Check how fresh the job ledger is
    question: How recently were live listings confirmed at their source?
  - id: listProviders
    intent: List every source with its live row count
    question: Which sources feed the job ledger, and how many live listings does each have?
  phrasing_ops: 7
  slug: jobopportunitiesapi-org-meta-api
- baseURL: https://api.jobopportunitiesapi.org
  baseurl_source: declared
  conformant_ops: 2
  description: Keyless, aggregate-only routes under /public/ (no rows, statistics only). Most of /public/* mirrors a keyed /v1 endpoint and is documented there; the two BETA history routes below have no keyed twin a
  name: jobopportunitiesapi-org Public API
  phrasing_intents:
  - id: getCompanyOpenRolesHistory
    intent: Get a company's open roles history
    question: How has a company's open roles changed over time?
  - id: getMarketSignalsHistory
    intent: Get market signals history
    question: How have market signals like hiring trends changed over time?
  - id: getSiteStats
    intent: Get the site's headline numbers
    question: How many jobs are live on Jobopportunitiesapi today?
  phrasing_ops: 3
  slug: jobopportunitiesapi-org-public-api
artifact_total: 28
asyncapis:
- description: ''
  name: Jobopportunitiesapi Org Webhooks
  slug: jobopportunitiesapi-org-webhooks
common:
- group: other
  href: https://artifacts.apis.io/jobopportunitiesapi-org/overlays/jobopportunitiesapi-org-companies-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/jobopportunitiesapi-org-companies-api-phrasing-overlay.yaml
- group: other
  href: https://artifacts.apis.io/jobopportunitiesapi-org/capabilities/jobopportunitiesapi-org-capability-edges.yml
  title: Job Opportunities API Business Capability Map
  type: CapabilityMap
  url: capabilities/jobopportunitiesapi-org-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/jobopportunitiesapi-org/finops/jobopportunitiesapi-org-finops.yml
  title: ''
  type: FinOps
  url: finops/jobopportunitiesapi-org-finops.yml
- group: design
  href: https://artifacts.apis.io/jobopportunitiesapi-org/asyncapi/jobopportunitiesapi-org-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/jobopportunitiesapi-org-webhooks.yml
- group: design
  href: https://artifacts.apis.io/jobopportunitiesapi-org/conventions/jobopportunitiesapi-org-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/jobopportunitiesapi-org-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://jobopportunitiesapi.org/trust
- group: other
  href: https://artifacts.apis.io/jobopportunitiesapi-org/a2a/jobopportunitiesapi-org-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/jobopportunitiesapi-org-a2a.yml
- group: build
  href: https://artifacts.apis.io/jobopportunitiesapi-org/integrations/jobopportunitiesapi-org-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/jobopportunitiesapi-org-integration-edges.yml
- group: auth
  href: https://artifacts.apis.io/jobopportunitiesapi-org/scopes/jobopportunitiesapi-org-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/jobopportunitiesapi-org-scopes.yml
- group: auth
  href: https://artifacts.apis.io/jobopportunitiesapi-org/security/jobopportunitiesapi-org-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/jobopportunitiesapi-org-trust-center.yml
- group: agent
  title: ''
  type: LLMsTxt
  url: https://jobopportunitiesapi.org/llms.txt
- group: operate
  title: ''
  type: RateLimits
  url: https://jobopportunitiesapi.org/rate-limits.yaml
- group: design
  title: ''
  type: Vocabulary
  url: https://jobopportunitiesapi.org/vocabulary.yaml
- group: start
  title: ''
  type: SignUp
  url: https://jobopportunitiesapi.org/login
- group: start
  title: ''
  type: DeveloperPortal
  url: https://jobopportunitiesapi.org/dashboard
- group: operate
  title: ''
  type: Support
  url: https://jobopportunitiesapi.org/contact
- group: company
  title: ''
  type: Blog
  url: https://jobopportunitiesapi.org/reports
- group: build
  title: ''
  type: Integrations
  url: https://jobopportunitiesapi.org/integrations
- group: other
  title: ''
  type: A2AAgentCard
  url: https://jobopportunitiesapi.org/.well-known/agent-card.json
- group: other
  title: ''
  type: APICatalog
  url: https://jobopportunitiesapi.org/.well-known/api-catalog
- group: start
  title: ''
  type: APIOnboarding
  url: https://jobopportunitiesapi.org/.well-known/api-onboarding
- group: auth
  title: ''
  type: SecurityTxt
  url: https://jobopportunitiesapi.org/.well-known/security.txt
- group: auth
  title: ''
  type: VulnerabilityDisclosure
  url: https://jobopportunitiesapi.org/security#disclosure
- group: auth
  title: ''
  type: Trust
  url: https://jobopportunitiesapi.org/trust
- group: other
  title: ''
  type: DataRetention
  url: https://jobopportunitiesapi.org/data-retention
- group: other
  title: ''
  type: DataProcessing
  url: https://jobopportunitiesapi.org/trust#dpa
- group: build
  title: ''
  type: Examples
  url: https://jobopportunitiesapi.org/examples.json
- group: build
  title: ''
  type: Postman
  url: https://jobopportunitiesapi.org/postman-collection.json
- group: other
  title: ''
  type: Subprocessors
  url: https://jobopportunitiesapi.org/trust#where-it-runs
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://jobopportunitiesapi.org/privacy#your-rights
- group: other
  title: ''
  type: DataResidency
  url: https://jobopportunitiesapi.org/trust#where-it-runs
- group: operate
  title: ''
  type: IncidentNotification
  url: https://jobopportunitiesapi.org/trust#security
- group: other
  title: ''
  type: NoticeAndAction
  url: https://jobopportunitiesapi.org/optout
- group: other
  title: ''
  type: ExitAssistance
  url: https://jobopportunitiesapi.org/trust#continuity
- group: build
  title: ''
  type: x-integration
  url: https://www.npmjs.com/package/@jobopportunitiesapi/piece-job-opportunities-api
- group: build
  title: ''
  type: x-integration
  url: https://www.npmjs.com/package/n8n-nodes-job-opportunities-api
- group: build
  title: ''
  type: x-integration
  url: https://github.com/lucagiftzek/joa-make
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/lucagiftzek/n8n-nodes-job-opportunities-api
- group: build
  href: https://artifacts.apis.io/jobopportunitiesapi-org/packages/jobopportunitiesapi-org-packages.yml
  title: ''
  type: SDKs
  url: packages/jobopportunitiesapi-org-packages.yml
- group: build
  href: https://artifacts.apis.io/jobopportunitiesapi-org/packages/jobopportunitiesapi-org-packages.yml
  title: ''
  type: Packages
  url: packages/jobopportunitiesapi-org-packages.yml
- group: agent
  href: https://artifacts.apis.io/jobopportunitiesapi-org/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: company
  title: ''
  type: Newsroom
  url: https://jobopportunitiesapi.org/media/film/v2/joa-launch-film-4k.mp4
- group: agent
  href: https://artifacts.apis.io/jobopportunitiesapi-org/agentic-access/jobopportunitiesapi-org-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/jobopportunitiesapi-org-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/jobopportunitiesapi-org/rate-limits/jobopportunitiesapi-org-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/jobopportunitiesapi-org-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/jobopportunitiesapi-org/plans/jobopportunitiesapi-org-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/jobopportunitiesapi-org-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/jobopportunitiesapi-org/rules/jobopportunitiesapi-org-rules.yml
  title: ''
  type: Spectral
  url: rules/jobopportunitiesapi-org-rules.yml
- group: design
  href: https://artifacts.apis.io/jobopportunitiesapi-org/json-ld/jobopportunitiesapi-org-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/jobopportunitiesapi-org-context.jsonld
- group: design
  href: https://artifacts.apis.io/jobopportunitiesapi-org/vocabulary/jobopportunitiesapi-org-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/jobopportunitiesapi-org-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/jobopportunitiesapi-org/data-model/jobopportunitiesapi-org-data-model.yml
  title: ''
  type: DataModel
  url: data-model/jobopportunitiesapi-org-data-model.yml
- group: design
  href: https://artifacts.apis.io/jobopportunitiesapi-org/conventions/jobopportunitiesapi-org-conventions.yml
  title: ''
  type: Conventions
  url: conventions/jobopportunitiesapi-org-conventions.yml
- group: auth
  href: https://artifacts.apis.io/jobopportunitiesapi-org/authentication/jobopportunitiesapi-org-authentication.yml
  title: ''
  type: Authentication
  url: authentication/jobopportunitiesapi-org-authentication.yml
- group: design
  href: https://artifacts.apis.io/jobopportunitiesapi-org/errors/jobopportunitiesapi-org-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/jobopportunitiesapi-org-problem-types.yml
- group: design
  href: https://artifacts.apis.io/jobopportunitiesapi-org/conformance/jobopportunitiesapi-org-conformance.yml
  title: ''
  type: Conformance
  url: conformance/jobopportunitiesapi-org-conformance.yml
- group: agent
  href: https://artifacts.apis.io/jobopportunitiesapi-org/llms/jobopportunitiesapi-org-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/jobopportunitiesapi-org-llms.txt
- group: agent
  href: https://artifacts.apis.io/jobopportunitiesapi-org/mcp/jobopportunitiesapi-org-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/jobopportunitiesapi-org-mcp.yml
- group: auth
  href: https://artifacts.apis.io/jobopportunitiesapi-org/well-known/jobopportunitiesapi-org-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/jobopportunitiesapi-org-security.txt
- group: auth
  href: https://artifacts.apis.io/jobopportunitiesapi-org/well-known/jobopportunitiesapi-org-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/jobopportunitiesapi-org-api-security.txt
- group: agent
  href: https://artifacts.apis.io/jobopportunitiesapi-org/well-known/jobopportunitiesapi-org-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/jobopportunitiesapi-org-well-known.yml
- group: other
  href: https://artifacts.apis.io/jobopportunitiesapi-org/hosts/jobopportunitiesapi-org-hosts.yml
  title: ''
  type: Hosts
  url: hosts/jobopportunitiesapi-org-hosts.yml
- group: other
  href: https://artifacts.apis.io/jobopportunitiesapi-org/vendors/jobopportunitiesapi-org-vendors.yml
  title: ''
  type: Vendors
  url: vendors/jobopportunitiesapi-org-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://jobopportunitiesapi.org/status
- group: auth
  title: ''
  type: Security
  url: https://jobopportunitiesapi.org/security
- group: start
  title: ''
  type: Sandbox
  url: https://jobopportunitiesapi.org/playground
- group: operate
  title: ''
  type: ChangeLog
  url: https://jobopportunitiesapi.org/changelog
- group: auth
  href: https://artifacts.apis.io/jobopportunitiesapi-org/security/jobopportunitiesapi-org-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/jobopportunitiesapi-org-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/jobopportunitiesapi-org/security/jobopportunitiesapi-org-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jobopportunitiesapi-org-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://jobopportunitiesapi.org/
- group: docs
  title: ''
  type: Documentation
  url: https://jobopportunitiesapi.org/docs
- group: docs
  title: ''
  type: APIReference
  url: https://jobopportunitiesapi.org/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://jobopportunitiesapi.org/docs/quickstart
- group: operate
  title: ''
  type: Roadmap
  url: https://jobopportunitiesapi.org/roadmap
- group: commercial
  title: ''
  type: Pricing
  url: https://jobopportunitiesapi.org/pricing
- group: start
  title: ''
  type: SignUp
  url: https://jobopportunitiesapi.org/register
- group: commercial
  title: ''
  type: TermsOfService
  url: https://jobopportunitiesapi.org/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://jobopportunitiesapi.org/privacy
- group: commercial
  href: https://artifacts.apis.io/jobopportunitiesapi-org/terms/jobopportunitiesapi-org-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/jobopportunitiesapi-org-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/jobopportunitiesapi-org/privacy/jobopportunitiesapi-org-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/jobopportunitiesapi-org-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/jobopportunitiesapi-org/eligibility/jobopportunitiesapi-org-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/jobopportunitiesapi-org-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/jobopportunitiesapi-org/ai-preferences/jobopportunitiesapi-org-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/jobopportunitiesapi-org-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/jobopportunitiesapi-org/data-license/jobopportunitiesapi-org-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/jobopportunitiesapi-org-data-license.yml
created: '2026-10-20'
description: 'Job Opportunities API (JOA) provides a read-only ledger of employer-direct job postings sourced from companies'' own career pages, applicant-tracking systems and public employment agencies. The API is read-only for job data: no /v1 endpoint creates, edits or posts a job, and POST is used only to send queries (similar jobs, job status, sponsor lookup) and to request background export packs. Every field is tagged published, inferred or absent, and closed roles are retained with a closure date and reason. The OpenAPI contract carries a worked example on its operations, and coverage, including gaps, is published openly and keylessly.'
examples:
- key_count: 9
  name: Job Opportunities API Examples
  slug: jobopportunitiesapi-org-examples
finops:
- has_sources: true
  method: derived
  name: Job Opportunities API Finops
  primary_unit: subscription
  service_category: ''
  slug: jobopportunitiesapi-org-finops
  template: false
image: https://jobopportunitiesapi.org/og-default.png
json_schemas:
- name: CompanyPage
  property_count: 5
  slug: jobopportunitiesapi-org-company-page
- name: Company
  property_count: 14
  slug: jobopportunitiesapi-org-company
- name: ExportPack
  property_count: 11
  slug: jobopportunitiesapi-org-export-pack
- name: HelpDocument
  property_count: 15
  slug: jobopportunitiesapi-org-help-document
- name: JobPage
  property_count: 4
  slug: jobopportunitiesapi-org-job-page
- name: Job
  property_count: 56
  slug: jobopportunitiesapi-org-job
- name: JobStatus
  property_count: 9
  slug: jobopportunitiesapi-org-job-status
- name: SimilarPage
  property_count: 6
  slug: jobopportunitiesapi-org-similar-page
- name: WithdrawnReason
  property_count: 0
  slug: jobopportunitiesapi-org-withdrawn-reason
jsonld:
- class_count: 6
  name: Jobopportunitiesapi Org Context
  property_count: 78
  slug: jobopportunitiesapi-org-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.jobopportunitiesapi.org.
  name: Job Opportunities API MCP Server
  slug: jobopportunitiesapi-org-mcp-yml
modified: '2026-12-06'
name: Job Opportunities API
nav: Providers
network: true
overview: 'Job Opportunities API publishes 5 API contracts, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Job Opportunities API, jobopportunitiesapi-org Jobs API, jobopportunitiesapi-org Meta API, and 1 more. Tagged areas include Job, Employment Data, Data Provenance, Job Board, and AI Agents.


  The Job Opportunities API catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Job Opportunities API''s developer surface includes signup flow, support, engineering blog, code examples, authentication, sandbox, changelog, and 73 more developer resources.'
plans:
- name: Job Opportunities API Plans Pricing
  plan_count: 9
  slug: jobopportunitiesapi-org-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 1
  name: Job Opportunities API Rate Limits
  slug: jobopportunitiesapi-org-rate-limits
rules:
- authorship: generated
  effective_rule_count: 118
  extends:
  - spectral:oas
  name: Job Opportunities API API Rules
  rule_count: 77
  severity_counts:
    error: 63
    hint: 0
    info: 3
    warn: 11
  slug: jobopportunitiesapi-org-rules
scopes:
- name: Job Opportunities API Scopes
  scope_count: 6
  slug: jobopportunitiesapi-org-scopes
  summary_line: 6 scopes · authorizationCode/clientCredentials
score:
  band: exemplar
  composite: 86.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 7.95
      facet: regulatory
      mean: 15.1
      score: 68.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 79.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 86.49
  coverage:
    artifact_dirs: 44
    catalog_earned: 88.8
    catalog_earned_first_party: 20.0
    catalog_gap: 26.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 95.7
    contract_governance: 22.0
    contract_quality: 87.6
    developer_ergonomics: 80.7
    discoverability: 98.3
    operational_transparency: 73.8
  previous_composite: 86.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 4
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 68.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/jobopportunitiesapi-org/jobopportunitiesapi-org-2026-11-03T134157.png
security:
- kind: authentication
  name: Job Opportunities API Authentication
  slug: jobopportunitiesapi-org-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Job Opportunities API Domain Security
  slug: jobopportunitiesapi-org-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Job Opportunities API Vulnerability Disclosure
  slug: jobopportunitiesapi-org-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Job Opportunities API Trust Center
  slug: jobopportunitiesapi-org-trust-center
  summary_line: GDPR
skill_count: 1
skills:
- name: list-jobs
  slug: jobopportunitiesapi-org-list-jobs
  url: https://artifacts.apis.io/jobopportunitiesapi-org/skills/jobopportunitiesapi-org-list-jobs.md
slug: jobopportunitiesapi-org
tags:
- Job
- Employment Data
- Data Provenance
- Job Board
- AI Agents
website: https://jobopportunitiesapi.org/
---
