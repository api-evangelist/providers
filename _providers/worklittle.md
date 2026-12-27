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
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: three_quarters
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: verified
    mcp_tool_quality: three_quarters
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 68.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 17
  human_in_the_loop: 0
  name: Worklittle Agentic Access
  operation_count: 64
  slug: worklittle-agentic-access
  summary_line: 64 operations · 17 acting
api_count: 4
apis:
- baseURL: https://api.worklittle.com
  baseurl_source: declared
  description: The Job Boards API from Worklittle — 8 operation(s) for job boards.
  name: Worklittle Job Boards API
  phrasing_intents:
  - id: getJobBoardsByCompanyBoard
    intent: Get a company's job board with organization
    question: What does a company's full job board look like with its organization details?
  - id: getJobBoardsByCompanyJobs
    intent: List a company's public jobs
    question: What jobs does a company have posted on its public job board?
  - id: getJobBoardsByCompanyJobsByIdOrSlug
    intent: Get a public job posting
    question: What are the details of a specific job posting on a company's board?
  - id: getJobBoardsByCompanyJobsByIdOrSlugJsonLd
    intent: Get Google JobPosting JSON-LD for a job
    question: How do I get structured data for a job posting so search engines can index it?
  - id: postJobBoardsByCompanyJobsByIdOrSlugParseResume
    intent: Autofill a job application from a resume
    question: Can I upload a resume so the job board autofills the application form?
  - id: postJobBoardsByCompanyJobsByIdOrSlugApply
    intent: Apply to a job posting
    question: How do I apply to a job posting on a company's board?
  phrasing_ops: 6
  slug: worklittle-job-boards-api
- baseURL: https://api.worklittle.com
  baseurl_source: declared
  conformant_ops: 0
  description: The consumer Jobs surface of the Worklittle API — 9 operations for market-wide job search, job detail, map clusters, suggestions, company search, market stats, account and profile resume upload.
  name: Worklittle Jobs API
  phrasing_intents:
  - id: getJobs
    intent: Search open jobs by keyword or company
    question: What remote jobs are open at a specific company right now?
  - id: getJobsSearch
    intent: Search jobs with the search endpoint
    question: Is there a dedicated search endpoint for jobs?
  - id: getJobsById
    intent: Get a job by id
    question: How do I read one job's full details?
  - id: getJobsMap
    intent: Get job clusters on a map
    question: Where are open jobs clustered on a map?
  - id: getJobsStats
    intent: Get market overview stats
    question: What does the market overview stats endpoint return?
  - id: getJobsSuggestions
    intent: Get job suggestions
    question: Can I get suggested jobs based on my search?
  - id: getCompanies
    intent: Search companies
    question: Which companies are in the jobs database?
  - id: getAccount
    intent: Get the API key owner's account
    question: What email and display name belong to my API key?
  phrasing_ops: 9
  slug: worklittle-jobs-api
- baseURL: https://api.worklittle.com
  baseurl_source: declared
  conformant_ops: 0
  description: The agent-documents API from Worklittle — 4 operation(s) for agent-documents.
  name: Worklittle Agent Documents API
  phrasing_intents:
  - id: postJobsResumes
    intent: Generate a resume for a job seeker
    question: How do I generate a resume for a job seeker?
  - id: postJobsCoverLetters
    intent: Generate a cover letter for a job seeker
    question: How do I write a cover letter for a job seeker?
  - id: getV1AgentTools
    intent: List agent tools
    question: What agent tools are available?
  - id: postV1AgentTool
    intent: Run an agent tool
    question: How do I run an agent tool?
  phrasing_ops: 4
  slug: worklittle-agent-documents-api
- baseURL: https://api.worklittle.com
  baseurl_source: declared
  description: The apply API from Worklittle — 5 operation(s) for apply.
  name: Worklittle Apply API
  phrasing_intents:
  - id: postJobsApply
    intent: Apply to a hosted job via the simple endpoint
    question: How do I apply to a hosted job with the simple /jobs/apply endpoint?
  - id: postJobsApplyById
    intent: Apply to a hosted job by ID
    question: Can I apply to a hosted job by passing its ID in the path?
  - id: getJobsApplied
    intent: List jobs I've applied to
    question: Which jobs have I already applied to?
  - id: getJobsAppliedById
    intent: Get one job application
    question: What is the status of one application I already submitted?
  - id: getJobsSaved
    intent: Get saved-job totals by stage
    question: How many jobs have I saved in each pipeline stage?
  - id: getAccountProfile
    intent: Get my full profile
    question: What work history, education and resume does my profile hold?
  - id: patchAccountProfile
    intent: Update my profile fields
    question: How do I change my email or phone number in my profile?
  - id: getAccountResumes
    intent: List my resumes
    question: Which resumes have I uploaded?
  phrasing_ops: 22
  slug: worklittle-apply-api
- baseURL: https://api.worklittle.com
  baseurl_source: declared
  description: The attendance API from Worklittle — 1 operation(s) for attendance.
  name: Worklittle Attendance API
  phrasing_intents:
  - id: getBusinessAttendance
    intent: List attendance and calendar events
    question: What did my employees clock in and out for this week?
  phrasing_ops: 1
  slug: worklittle-attendance-api
- baseURL: https://api.worklittle.com
  baseurl_source: declared
  description: The billing API from Worklittle — 1 operation(s) for billing.
  name: Worklittle Billing API
  phrasing_intents:
  - id: getUsage
    intent: List usage and audit logs
    question: How much AI and free usage has my organization burned?
  phrasing_ops: 1
  slug: worklittle-billing-api
- baseURL: https://api.worklittle.com
  baseurl_source: declared
  description: The candidates API from Worklittle — 3 operation(s) for candidates.
  name: Worklittle Candidates API
  phrasing_intents:
  - id: getBusinessJobsPipelineStages
    intent: List hiring pipeline stages
    question: What stages make up a hiring pipeline?
  - id: getBusinessCandidates
    intent: List or patch candidates
    question: How do I list the candidates in my hiring pipeline?
  - id: getBusinessCandidatesById
    intent: Get a candidate
    question: How do I see one candidate's profile?
  phrasing_ops: 3
  slug: worklittle-candidates-api
- baseURL: https://api.worklittle.com
  baseurl_source: declared
  description: The documents API from Worklittle — 1 operation(s) for documents.
  name: Worklittle Documents API
  phrasing_intents:
  - id: getBusinessDocuments
    intent: List HR documents
    question: What HR documents exist for my company?
  phrasing_ops: 1
  slug: worklittle-documents-api
- baseURL: https://api.worklittle.com
  baseurl_source: declared
  description: The email-offers API from Worklittle — 3 operation(s) for email-offers.
  name: Worklittle Email Offers API
  phrasing_intents:
  - id: getBusinessEmails
    intent: Manage email templates
    question: How do I create and edit the email templates my ATS sends?
  - id: getBusinessEmailsSent
    intent: List sent emails with open stats
    question: Which emails have we sent to a candidate, and how many were opened?
  - id: getBusinessEmailsSentById
    intent: Get a sent email with open rollups
    question: Did a candidate open a specific email we sent them?
  phrasing_ops: 3
  slug: worklittle-email-offers-api
- baseURL: https://api.worklittle.com
  baseurl_source: declared
  description: The employees API from Worklittle — 2 operation(s) for employees.
  name: Worklittle Employees API
  phrasing_intents:
  - id: getBusinessEmployees
    intent: List employees
    question: How do I list all employees in my business?
  - id: getBusinessEmployeesById
    intent: Get an employee
    question: How do I look up one employee by ID?
  phrasing_ops: 2
  slug: worklittle-employees-api
- baseURL: https://api.worklittle.com
  baseurl_source: declared
  description: The employer-jobs API from Worklittle — 1 operation(s) for employer-jobs.
  name: Worklittle Employer Jobs API
  phrasing_intents:
  - id: getBusinessJobsByIdApplications
    intent: List applications for a job
    question: Who has applied to a particular job?
  phrasing_ops: 1
  slug: worklittle-employer-jobs-api
- baseURL: https://api.worklittle.com
  baseurl_source: declared
  description: The job-listings API from Worklittle — 2 operation(s) for job-listings.
  name: Worklittle Job Listings API
  phrasing_intents:
  - id: getBusinessJobs
    intent: List job listings
    question: What job listings does my company have open?
  - id: patchBusinessJobsById
    intent: Update or delete a job listing
    question: How do I close a job listing that's been filled?
  phrasing_ops: 2
  slug: worklittle-job-listings-api
- baseURL: https://api.worklittle.com
  baseurl_source: declared
  description: The organization API from Worklittle — 2 operation(s) for organization.
  name: Worklittle Organization API
  phrasing_intents:
  - id: getBusinessTeams
    intent: Manage company organizations
    question: How do I list the company organizations in Worklittle?
  - id: getBusinessQuestions
    intent: Manage interview questions
    question: What interview questions are available for my company?
  phrasing_ops: 2
  slug: worklittle-organization-api
- baseURL: https://api.worklittle.com
  baseurl_source: declared
  description: The surveys API from Worklittle — 2 operation(s) for surveys.
  name: Worklittle Surveys API
  phrasing_intents:
  - id: getBusinessSurveys
    intent: List my surveys
    question: Which surveys have I created?
  - id: getBusinessSurveysById
    intent: Get a survey
    question: What questions and settings does a survey have?
  phrasing_ops: 2
  slug: worklittle-surveys-api
- baseURL: https://api.worklittle.com
  baseurl_source: declared
  description: The webhooks API from Worklittle — 2 operation(s) for webhooks.
  name: Worklittle Webhooks API
  phrasing_intents:
  - id: getBusinessWebhooks
    intent: List or create webhooks
    question: Which webhooks are configured for my business?
  - id: getBusinessWebhooksById
    intent: Get, patch or delete a webhook
    question: What URL and events does a specific webhook use?
  phrasing_ops: 2
  slug: worklittle-webhooks-api
- baseURL: https://api.worklittle.com
  baseurl_source: declared
  description: The People API from Worklittle, for people.
  name: Worklittle People API
  phrasing_intents:
  - id: getPeople
    intent: Search people in the platform
    question: How do I find people who have applied to jobs on the platform?
  - id: getPeopleByIdResume
    intent: Unlock a person's resume
    question: Can I unlock a candidate's resume to read it?
  - id: getPeopleByIdContact
    intent: Unlock a person's contact details
    question: Can I unlock a candidate's contact email and phone?
  phrasing_ops: 3
  slug: worklittle-people-api
artifact_total: 43
asyncapis:
- description: ''
  name: Worklittle Webhooks
  slug: worklittle-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/worklittle/agentic-access/worklittle-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/worklittle-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/worklittle/finops/worklittle-finops.yml
  title: ''
  type: FinOps
  url: finops/worklittle-finops.yml
- group: design
  href: https://artifacts.apis.io/worklittle/rules/worklittle-rules.yml
  title: ''
  type: Spectral
  url: rules/worklittle-rules.yml
- group: design
  href: https://artifacts.apis.io/worklittle/json-ld/worklittle-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/worklittle-context.jsonld
- group: design
  href: https://artifacts.apis.io/worklittle/vocabulary/worklittle-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/worklittle-vocabulary.yml
- group: other
  href: https://artifacts.apis.io/worklittle/hosts/worklittle-hosts.yml
  title: ''
  type: Hosts
  url: hosts/worklittle-hosts.yml
- group: build
  href: https://artifacts.apis.io/worklittle/integrations/worklittle-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/worklittle-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/worklittle/vendors/worklittle-vendors.yml
  title: ''
  type: Vendors
  url: vendors/worklittle-vendors.yml
- group: docs
  title: ''
  type: APIReference
  url: https://docs.worklittle.com/llms.txt
- group: company
  title: ''
  type: BlogRSS
  url: https://worklittle.com/feed.xml
- group: other
  href: https://artifacts.apis.io/worklittle/capabilities/worklittle-capability-edges.yml
  title: Worklittle Business Capability Map
  type: CapabilityMap
  url: capabilities/worklittle-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/worklittle/authentication/worklittle-authentication.yml
  title: ''
  type: Authentication
  url: authentication/worklittle-authentication.yml
- group: auth
  href: https://artifacts.apis.io/worklittle/security/worklittle-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/worklittle-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/worklittle/mcp/worklittle-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/worklittle-mcp.yml
- group: agent
  href: https://artifacts.apis.io/worklittle/llms/worklittle-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/worklittle-llms.txt
- group: other
  href: https://artifacts.apis.io/worklittle/a2a/worklittle-agent-manifest.json
  title: ''
  type: AgentManifest
  url: a2a/worklittle-agent-manifest.json
- group: company
  title: ''
  type: Website
  url: https://worklittle.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.worklittle.com
- group: build
  href: https://artifacts.apis.io/worklittle/packages/worklittle-packages.yml
  title: ''
  type: Packages
  url: packages/worklittle-packages.yml
- group: build
  href: https://artifacts.apis.io/worklittle/packages/worklittle-packages.yml
  title: ''
  type: SDKs
  url: packages/worklittle-packages.yml
- group: build
  href: https://artifacts.apis.io/worklittle/cli/worklittle-cli.yml
  title: ''
  type: CLI
  url: cli/worklittle-cli.yml
- group: agent
  href: https://artifacts.apis.io/worklittle/well-known/worklittle-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/worklittle-well-known.yml
- group: build
  href: https://artifacts.apis.io/worklittle/mcp/worklittle-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/worklittle-tool-crosswalk.yml
- group: auth
  href: https://artifacts.apis.io/worklittle/scopes/worklittle-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/worklittle-scopes.yml
- group: design
  href: https://artifacts.apis.io/worklittle/conformance/worklittle-conformance.yml
  title: ''
  type: Conformance
  url: conformance/worklittle-conformance.yml
- group: design
  href: https://artifacts.apis.io/worklittle/errors/worklittle-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/worklittle-problem-types.yml
- group: design
  href: https://artifacts.apis.io/worklittle/lifecycle/worklittle-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/worklittle-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://docs.worklittle.com/business/resources/status
- group: design
  href: https://artifacts.apis.io/worklittle/conventions/worklittle-conventions.yml
  title: ''
  type: Conventions
  url: conventions/worklittle-conventions.yml
- group: operate
  href: https://artifacts.apis.io/worklittle/changelog/worklittle-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/worklittle-changelog.yml
- group: design
  href: https://artifacts.apis.io/worklittle/data-model/worklittle-data-model.yml
  title: ''
  type: DataModel
  url: data-model/worklittle-data-model.yml
- group: design
  href: https://artifacts.apis.io/worklittle/asyncapi/worklittle-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/worklittle-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/worklittle/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/worklittle/plans/worklittle-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/worklittle-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/worklittle/rate-limits/worklittle-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/worklittle-rate-limits.yml
- group: other
  href: https://artifacts.apis.io/worklittle/overlays/worklittle-jobs-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/worklittle-jobs-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/worklittle/overlays/worklittle-platform-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/worklittle-platform-api-overlay.yaml
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.worklittle.com/jobs/get-started/overview
- group: operate
  title: ''
  type: Support
  url: https://docs.worklittle.com/help/privacy-safety/contact-support
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/worklittle
- group: commercial
  title: ''
  type: Pricing
  url: https://docs.worklittle.com/jobs/get-started/pricing
- group: start
  title: ''
  type: SignUp
  url: https://worklittle.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://worklittle.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://worklittle.com/privacy
- group: docs
  title: ''
  type: Documentation
  url: https://docs.worklittle.com
- group: commercial
  href: https://artifacts.apis.io/worklittle/terms/worklittle-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/worklittle-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/worklittle/privacy/worklittle-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/worklittle-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/worklittle/eligibility/worklittle-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/worklittle-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/worklittle/ai-preferences/worklittle-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/worklittle-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/worklittle/data-license/worklittle-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/worklittle-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/worklittle/agent-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/worklittle/jobs-mcp
created: '2026-08-24'
description: 'Worklittle is a workforce-intelligence platform covering job discovery, auto-apply, embedded careers boards, ATS sync and sourcing over one API. It splits into two halves: Jobs, the market-wide index plus candidate-facing apply and document tools including commute search on a geocoded job map, and Business, an employer hiring workspace with postings, an ATS pipeline, employees, HR documents and webhooks. The public contract is a $ref-based OpenAPI 3.1 document served from docs.worklittle.com/openapi/openapi.yaml resolving to 47 paths across jobs, platform and job-board surfaces on api.worklittle.com, with bearer sk-wl-api01 authentication plus an OAuth 2.0 authorization server (RFC 8414, PKCE, dynamic registration) backing MCP Connect. Worklittle operates a live remote MCP server at mcp.worklittle.com (101 documented tools, 13 anonymously introspectable), ships first-party TypeScript and Python SDKs and a CLI on npm, PyPI and Homebrew, and publishes a 99KB llms.txt plus a docs
  agent manifest.'
finops:
- has_sources: true
  method: derived
  name: Worklittle Finops
  primary_unit: 1m input tokens
  service_category: ''
  slug: worklittle-finops
  template: false
image: https://docs.worklittle.com/social-banner.png
json_schemas:
- name: ApplyBody
  property_count: 6
  slug: worklittle-apply-body
- name: ResumeFile
  property_count: 3
  slug: worklittle-resume-file
jsonld:
- class_count: 2
  name: Worklittle Context
  property_count: 9
  slug: worklittle-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.worklittle.com over HTTP requiring an API key; 13 tools listed.
  name: Worklittle MCP Server
  slug: worklittle
modified: '2026-10-06'
name: Worklittle
nav: Providers
network: true
overview: 'Worklittle publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 16 APIs, including Job Boards API, Jobs API, Agent Documents API, and 13 more. Tagged areas include Job Search, Applicant Tracking, Recruiting, Workforce Intelligence, and Job Board.


  The Worklittle catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Worklittle''s developer surface includes API reference, authentication, CLI, changelog, getting-started guide, support, pricing, and 45 more developer resources.'
plans:
- name: Worklittle Plans Pricing
  plan_count: 5
  slug: worklittle-plans-pricing
- name: Worklittle Price Estimates
  plan_count: 0
  slug: worklittle-price-estimates
random_paper: 25
rate_limits:
- limit_count: 10
  name: Worklittle Rate Limits
  slug: worklittle-rate-limits
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: Worklittle API Rules
  rule_count: 50
  severity_counts:
    error: 46
    hint: 0
    info: 2
    warn: 2
  slug: worklittle-rules
scopes:
- name: Worklittle Scopes
  scope_count: 11
  slug: worklittle-scopes
  summary_line: 11 scopes · authorizationCode
score:
  band: strong
  composite: 60.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 15.1
      score: 29.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 58.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.04
  coverage:
    artifact_dirs: 46
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 22.0
    contract_quality: 63.6
    developer_ergonomics: 41.9
    discoverability: 80.0
    operational_transparency: 54.8
  previous_composite: 60.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 16
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/worklittle/worklittle-2026-09-02T170938.png
security:
- kind: authentication
  name: Worklittle Authentication
  slug: worklittle-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Worklittle Domain Security
  slug: worklittle-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 13
skills:
- name: apply-with-ai
  slug: apply-with-ai
- name: candidates
  slug: candidates
- name: capability-map
  slug: capability-map
- name: employees
  slug: employees
- name: job-alerts
  slug: job-alerts
- name: job-search
  slug: job-search
- name: market-stats
  slug: market-stats
- name: mcp-install
  slug: mcp-install
- name: people-search
  slug: people-search
- name: post-a-job
  slug: post-a-job
- name: resume-cover-letter
  slug: resume-cover-letter
- name: worklittle-best-practices
  slug: worklittle-best-practices
- name: worklittle-docs
  slug: worklittle-docs
slug: worklittle
tags:
- Job Search
- Applicant Tracking
- Recruiting
- Workforce Intelligence
- Job Board
- Webhook
- MCP
website: https://worklittle.com
---
