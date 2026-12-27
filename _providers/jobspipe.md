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
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: verified
    agentic_access: unknown
    agentic_commerce: self
    auth_clarity: served
    cli: quarter
    consent_identity: deployed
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
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 82.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.jobspipe.dev
  baseurl_source: declared
  description: The Account API from JobsPipe — 1 operation(s) for account.
  name: JobsPipe Account API
  phrasing_intents:
  - id: getAccount
    intent: See which account my key belongs to
    question: Which JobsPipe account does my API key belong to?
  - id: submitFeedback
    intent: Report a data or tool issue
    question: A search missed a posting that exists, how do I report it?
  phrasing_ops: 2
  slug: jobspipe-account-api
- baseURL: https://api.jobspipe.dev
  baseurl_source: declared
  description: The Billing API from JobsPipe — 1 operation(s) for billing.
  name: JobsPipe Billing API
  phrasing_intents:
  - id: createBillingCheckout
    intent: Start a package purchase
    question: How do I get a customer to buy a new JobsPipe package?
  phrasing_ops: 1
  slug: jobspipe-billing-api
- baseURL: https://api.jobspipe.dev
  baseurl_source: declared
  description: The Companies API from JobsPipe — 3 operation(s) for companies.
  name: JobsPipe Companies API
  phrasing_intents:
  - id: getCompany
    intent: Look up a company's profile
    question: How do I get the logo, headcount and headquarters of a company from its domain?
  - id: suggestCompanies
    intent: Suggest companies for a name
    question: Which companies have open jobs whose name starts with a word I type?
  - id: searchCompaniesByTechnology
    intent: Find companies using a technology
    question: Which companies mention a given technology in their job postings?
  - id: getCompanyTechnologies
    intent: Get one company's tech stack from its jobs
    question: What technologies does a company name in its own job postings?
  phrasing_ops: 4
  slug: jobspipe-companies-api
- baseURL: https://api.jobspipe.dev
  baseurl_source: declared
  description: The Jobs API from JobsPipe — 2 operation(s) for jobs.
  name: JobsPipe Jobs API
  phrasing_intents:
  - id: searchJobs
    intent: Search live job postings
    question: How do I find open software engineering jobs in the US?
  - id: exportJobs
    intent: Export a job search as a CSV
    question: How do I download a whole job search result as a CSV file?
  - id: exportJobsGet
    intent: Export a job search as CSV
    question: How do I download all the results of a job search as a CSV file?
  - id: estimateJobsExport
    intent: Estimate the cost of a job export
    question: How many credits would a job export cost before I run it?
  - id: agenticSearchJobs
    intent: Search jobs from plain language
    question: Can I ask for a senior backend engineer in Berlin with visa sponsorship?
  - id: searchHiringCompanies
    intent: List companies hiring for a job search
    question: Which companies are hiring for a given job title across the market?
  - id: getCompanyProfile
    intent: Get a company's hiring and technology page
    question: What is changing at a company in hiring and technology?
  - id: summarizeCompanyProfile
    intent: Summarize a company page in 3 to 5 sentences
    question: What is changing at a company in hiring, investor or government terms?
  phrasing_ops: 8
  slug: jobspipe-jobs-api
- baseURL: https://api.jobspipe.dev
  baseurl_source: declared
  description: The Labour Market Insights API from JobsPipe — 10 operation(s) for labour market insights.
  name: JobsPipe Labour Market Insights API
  phrasing_intents:
  - id: insightsSalaryBenchmark
    intent: Get advertised salary percentiles for a title
    question: What is the advertised salary range for data engineers in the US?
  phrasing_ops: 1
  slug: jobspipe-labour-market-insights-api
- baseURL: https://api.jobspipe.dev
  baseurl_source: declared
  description: The Monitors API from JobsPipe — 4 operation(s) for monitors.
  name: JobsPipe Monitors API
  phrasing_intents:
  - id: createMonitor
    intent: Create a monitor for job ids
    question: How do I get notified when specific job ids are filled?
  - id: listMonitors
    intent: List my job monitors
    question: Which job monitors have I set up?
  - id: upsertMonitor
    intent: Create or update a monitor by external id
    question: Can I update a monitor's job ids by my own external id?
  - id: getMonitor
    intent: Get a monitor
    question: What records and expiry does a monitor have?
  - id: deleteMonitor
    intent: Delete a monitor
    question: How do I stop a monitor from sending notifications?
  - id: restoreMonitor
    intent: Restore a deleted monitor
    question: Can I bring back a monitor I deleted by accident?
  - id: renewMonitor
    intent: Renew a monitor's expiry
    question: Can I extend a monitor's expiry after it expired?
  - id: addMonitorIds
    intent: Add job ids to a monitor
    question: How do I add new job ids to an existing monitor?
  phrasing_ops: 10
  slug: jobspipe-monitors-api
- baseURL: https://api.jobspipe.dev
  baseurl_source: declared
  description: The Sandbox API from JobsPipe — 4 operation(s) for sandbox.
  name: JobsPipe Sandbox API
  slug: jobspipe-sandbox-api
- baseURL: https://api.jobspipe.dev
  baseurl_source: declared
  description: The Stack API from JobsPipe — 1 operation(s) for stack.
  name: JobsPipe Stack API
  phrasing_intents:
  - id: scanStack
    intent: Scan a domain's technology stack
    question: Which technologies does a given domain run?
  phrasing_ops: 1
  slug: jobspipe-stack-api
- baseURL: https://api.jobspipe.dev
  baseurl_source: declared
  description: The Technologies API from JobsPipe — 3 operation(s) for technologies.
  name: JobsPipe Technologies API
  phrasing_intents:
  - id: listTechnologies
    intent: List technologies ranked by hiring
    question: Which technologies are most in demand across job postings?
  - id: exportTechnologies
    intent: Export companies using a technology
    question: Can I download every company that uses a given technology?
  - id: resolveTechnologies
    intent: Resolve technology names to slugs
    question: How do I turn a product name into the slug a company search uses?
  - id: getTechnology
    intent: Get a technology's hiring and adoption
    question: Which countries and occupations hire most for a technology?
  phrasing_ops: 4
  slug: jobspipe-technologies-api
- baseURL: https://api.jobspipe.dev
  baseurl_source: declared
  description: Find work emails, personal emails and phone numbers for people.
  name: JobsPipe Contacts API
  phrasing_intents:
  - id: enrichEmail
    intent: Find work or personal emails for people
    question: How do I find a person's work email from their LinkedIn profile?
  - id: enrichPhone
    intent: Find phone numbers for people
    question: How do I find a phone number for someone from their LinkedIn profile?
  phrasing_ops: 2
  slug: jobspipe-contacts-api
- baseURL: https://api.jobspipe.dev
  baseurl_source: declared
  description: US WARN Act layoff and closure notices, with the company each names.
  name: JobsPipe Layoffs API
  phrasing_intents:
  - id: searchLayoffs
    intent: Search WARN Act layoff notices
    question: Has any company in California filed a WARN notice this year?
  phrasing_ops: 1
  slug: jobspipe-layoffs-api
- baseURL: https://api.jobspipe.dev
  baseurl_source: declared
  description: Read a board or search a source live, without waiting for a crawl.
  name: JobsPipe Live API
  phrasing_intents:
  - id: listLiveSources
    intent: List sources a live fetch can read
    question: Which company boards and job searches can I fetch live?
  - id: fetchLive
    intent: Fetch live postings from a board or search
    question: How do I get the latest postings from a company's careers page right now?
  phrasing_ops: 2
  slug: jobspipe-live-api
artifact_total: 45
asyncapis:
- description: ''
  name: Jobspipe Webhooks
  slug: jobspipe-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/jobspipe/finops/jobspipe-finops.yml
  title: ''
  type: FinOps
  url: finops/jobspipe-finops.yml
- group: operate
  href: https://artifacts.apis.io/jobspipe/changelog/jobspipe-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/jobspipe-changelog.yml
- group: start
  href: https://artifacts.apis.io/jobspipe/sandbox/jobspipe-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/jobspipe-sandbox.yml
- group: build
  href: https://artifacts.apis.io/jobspipe/integrations/jobspipe-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/jobspipe-integration-edges.yml
- group: docs
  title: ''
  type: OpenAPI
  url: https://jobspipe.dev/openapi.json
- group: design
  title: ''
  type: Spectral
  url: https://jobspipe.dev/governance/spectral.yaml
- group: design
  title: ''
  type: Vocabulary
  url: https://jobspipe.dev/governance/vocabulary.yaml
- group: design
  title: ''
  type: Conformance
  url: https://jobspipe.dev/governance/conformance.yaml
- group: other
  title: ''
  type: Overlay
  url: https://jobspipe.dev/governance/overlay.json
- group: agent
  title: ''
  type: AgenticAccess
  url: https://jobspipe.dev/governance/agentic-access.json
- group: other
  title: ''
  type: Governance
  url: https://jobspipe.dev/governance
- group: operate
  title: ''
  type: Deprecation
  url: https://jobspipe.dev/trust/compliance#api-versioning-and-deprecation
- group: operate
  title: ''
  type: SupportLifetime
  url: https://jobspipe.dev/trust/compliance#support-lifetime
- group: design
  title: ''
  type: Idempotency
  url: https://docs.jobspipe.dev/api-reference/errors
- group: design
  title: ''
  type: ErrorCatalog
  url: https://docs.jobspipe.dev/api-reference/errors
- group: design
  title: ''
  type: Pagination
  url: https://docs.jobspipe.dev/api-reference/pagination
- group: operate
  title: ''
  type: RateLimits
  url: https://docs.jobspipe.dev/usage/rate-limits
- group: design
  title: ''
  type: Webhooks
  url: https://docs.jobspipe.dev/api-reference/webhooks
- group: design
  title: ''
  type: DataModel
  url: https://docs.jobspipe.dev/api-reference/job-schema
- group: auth
  title: ''
  type: Authentication
  url: https://docs.jobspipe.dev/authentication
- group: auth
  title: ''
  type: OAuthScopes
  url: https://api.jobspipe.dev/.well-known/oauth-protected-resource
- group: design
  title: ''
  type: ProtectedResourceMetadata
  url: https://api.jobspipe.dev/.well-known/oauth-protected-resource
- group: design
  title: ''
  type: AuthorizationServerMetadata
  url: https://api.jobspipe.dev/.well-known/oauth-authorization-server
- group: other
  title: ''
  type: OpenIDConfiguration
  url: https://jobspipe.dev/.well-known/openid-configuration
- group: other
  title: ''
  type: APICatalog
  url: https://jobspipe.dev/.well-known/api-catalog
- group: agent
  title: ''
  type: WellKnown
  url: https://jobspipe.dev/.well-known/api-catalog
- group: auth
  title: ''
  type: SecurityTxt
  url: https://jobspipe.dev/.well-known/security.txt
- group: other
  title: ''
  type: HTTPMessageSignatures
  url: https://jobspipe.dev/.well-known/http-message-signatures-directory
- group: other
  title: ''
  type: ContentSignal
  url: https://jobspipe.dev/robots.txt
- group: agent
  title: ''
  type: AgenticCommerce
  url: https://jobspipe.dev/.well-known/ucp.json
- group: agent
  title: ''
  type: MCPServer
  url: https://mcp.jobspipe.dev/mcp
- group: agent
  title: ''
  type: MCPServerCard
  url: https://jobspipe.dev/.well-known/mcp/server-card.json
- group: other
  title: ''
  type: AgentCard
  url: https://jobspipe.dev/.well-known/agent-card.json
- group: agent
  title: ''
  type: AgentSkill
  url: https://jobspipe.dev/.well-known/agent-skills/index.json
- group: agent
  title: ''
  type: LLMsTxt
  url: https://jobspipe.dev/llms.txt
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.jobspipe.dev/quickstart
- group: docs
  title: ''
  type: APIReference
  url: https://docs.jobspipe.dev/api-reference/jobs-search
- group: build
  title: ''
  type: SDK
  url: https://pypi.org/project/jobspipe/
- group: build
  title: ''
  type: SDK
  url: https://pkg.go.dev/github.com/jobspipe/jobspipe-go
- group: build
  title: ''
  type: CLI
  url: https://www.npmjs.com/package/jobspipe-cli
- group: build
  title: ''
  type: Examples
  url: https://github.com/jobspipe/job-board-starter
- group: commercial
  title: ''
  type: Pricing
  url: https://jobspipe.dev/pricing
- group: operate
  title: ''
  type: Support
  url: https://jobspipe.dev/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://jobspipe.dev/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://jobspipe.dev/privacy
- group: other
  title: ''
  type: AcceptableUse
  url: https://jobspipe.dev/acceptable-use
- group: auth
  title: ''
  type: Compliance
  url: https://jobspipe.dev/trust/compliance
- group: commercial
  title: ''
  type: DataProcessingAgreement
  url: https://jobspipe.dev/dpa
- group: other
  title: ''
  type: Subprocessors
  url: https://jobspipe.dev/dpa#sub-processors
- group: operate
  title: ''
  type: IncidentNotification
  url: https://jobspipe.dev/dpa#breach-notification
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://jobspipe.dev/trust/privacy-compliance
- group: other
  title: ''
  type: DataResidency
  url: https://jobspipe.dev/trust/compliance#data-residency
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://jobspipe.dev/.well-known/gpc.json
- group: design
  title: ''
  type: AccessibilityConformance
  url: https://jobspipe.dev/trust/compliance#accessibility
- group: other
  title: ''
  type: AgeAssurance
  url: https://jobspipe.dev/privacy#children
- group: other
  title: ''
  type: NoticeAndAction
  url: https://jobspipe.dev/trust/abuse
- group: other
  title: ''
  type: ExitAssistance
  url: https://jobspipe.dev/trust/compliance#switching-and-exit
- group: other
  title: ''
  type: SBOM
  url: https://jobspipe.dev/sbom.json
- group: other
  href: https://artifacts.apis.io/jobspipe/capabilities/jobspipe-capability-edges.yml
  title: JobsPipe Business Capability Map
  type: CapabilityMap
  url: capabilities/jobspipe-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/jobspipe/agentic-access/jobspipe-agentic-access.json
  title: ''
  type: AgenticAccess
  url: agentic-access/jobspipe-agentic-access.json
- group: operate
  href: https://artifacts.apis.io/jobspipe/rate-limits/jobspipe-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/jobspipe-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/jobspipe/plans/jobspipe-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/jobspipe-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/jobspipe/rules/jobspipe-rules.yml
  title: ''
  type: Spectral
  url: rules/jobspipe-rules.yml
- group: design
  href: https://artifacts.apis.io/jobspipe/json-ld/jobspipe-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/jobspipe-context.jsonld
- group: design
  href: https://artifacts.apis.io/jobspipe/vocabulary/jobspipe-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/jobspipe-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/jobspipe/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/jobspipe/asyncapi/jobspipe-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/jobspipe-webhooks.yml
- group: design
  href: https://artifacts.apis.io/jobspipe/data-model/jobspipe-data-model.yml
  title: ''
  type: DataModel
  url: data-model/jobspipe-data-model.yml
- group: design
  href: https://artifacts.apis.io/jobspipe/conventions/jobspipe-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/jobspipe-conventions.yml
- group: design
  href: https://artifacts.apis.io/jobspipe/conventions/jobspipe-conventions.yml
  title: ''
  type: Conventions
  url: conventions/jobspipe-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://jobspipe.dev/trust
- group: auth
  title: ''
  type: Security
  url: https://jobspipe.dev/trust/security
- group: auth
  href: https://artifacts.apis.io/jobspipe/authentication/jobspipe-authentication.yml
  title: ''
  type: Authentication
  url: authentication/jobspipe-authentication.yml
- group: design
  href: https://artifacts.apis.io/jobspipe/errors/jobspipe-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/jobspipe-problem-types.yml
- group: design
  href: https://artifacts.apis.io/jobspipe/conformance/jobspipe-conformance.yml
  title: ''
  type: Conformance
  url: conformance/jobspipe-conformance.yml
- group: agent
  href: https://artifacts.apis.io/jobspipe/llms/jobspipe-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/jobspipe-llms.txt
- group: other
  href: https://artifacts.apis.io/jobspipe/a2a/jobspipe-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/jobspipe-a2a.yml
- group: agent
  href: https://artifacts.apis.io/jobspipe/mcp/jobspipe-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/jobspipe-mcp.yml
- group: auth
  href: https://artifacts.apis.io/jobspipe/well-known/jobspipe-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/jobspipe-security.txt
- group: agent
  href: https://artifacts.apis.io/jobspipe/well-known/jobspipe-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/jobspipe-well-known.yml
- group: other
  href: https://artifacts.apis.io/jobspipe/hosts/jobspipe-hosts.yml
  title: ''
  type: Hosts
  url: hosts/jobspipe-hosts.yml
- group: build
  href: https://artifacts.apis.io/jobspipe/packages/jobspipe-packages.yml
  title: ''
  type: SDKs
  url: packages/jobspipe-packages.yml
- group: build
  href: https://artifacts.apis.io/jobspipe/packages/jobspipe-packages.yml
  title: ''
  type: Packages
  url: packages/jobspipe-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.jobspipe.dev
- group: start
  title: ''
  type: Sandbox
  url: https://jobspipe.dev/sandbox
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/jobspipe
- group: start
  title: ''
  type: DeveloperPortal
  url: https://jobspipe.dev/developers
- group: operate
  title: ''
  type: ChangeLog
  url: https://jobspipe.dev/changelog
- group: auth
  href: https://artifacts.apis.io/jobspipe/security/jobspipe-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/jobspipe-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/jobspipe/security/jobspipe-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/jobspipe-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/jobspipe/security/jobspipe-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jobspipe-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://jobspipe.dev
- group: docs
  title: ''
  type: Documentation
  url: https://docs.jobspipe.dev
- group: docs
  title: ''
  type: APIReference
  url: https://api.jobspipe.dev/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://jobspipe.dev/jobs-api.md
- group: operate
  title: ''
  type: Support
  url: https://jobspipe.dev/contact.md
- group: company
  title: ''
  type: Blog
  url: https://jobspipe.dev/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://jobspipe.dev/pricing.md
- group: start
  title: ''
  type: SignUp
  url: https://jobspipe.dev/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://jobspipe.dev/terms.md
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://jobspipe.dev/privacy.md
- group: other
  title: JobsPipe apis.json (provider-hosted index)
  type: APIsJSON
  url: https://jobspipe.dev/apis.json
- group: other
  href: https://artifacts.apis.io/jobspipe/overlays/jobspipe-overlay.json
  title: JobsPipe agent overlay (provider-published, saved verbatim)
  type: Overlay
  url: overlays/jobspipe-overlay.json
- group: commercial
  href: https://artifacts.apis.io/jobspipe/terms/jobspipe-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/jobspipe-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/jobspipe/privacy/jobspipe-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/jobspipe-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/jobspipe/deprecation/jobspipe-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/jobspipe-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/jobspipe/compliance/jobspipe-compliance.yml
  title: ''
  type: Attestations
  url: compliance/jobspipe-compliance.yml
- group: other
  href: https://artifacts.apis.io/jobspipe/eligibility/jobspipe-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/jobspipe-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/jobspipe/data-license/jobspipe-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/jobspipe-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/jobspipe/jobspipe-cli
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/jobspipe/skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/jobspipe/rakazo-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/jobspipe/cursor-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/jobspipe/jobspipe-plugin
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://jobspipe.dev/.well-known/skills/index.json
created: '2026-10-02'
description: JobsPipe provides a universal jobs API and hiring-signal platform that aggregates and normalizes job postings from over 30 applicant tracking systems and job boards, including LinkedIn, Indeed, Workday, Greenhouse, Lever, and Ashby. It offers real-time webhooks, AI-parsed salary ranges, and historical data, enabling AI agents and developers to integrate comprehensive job market data into their applications.
finops:
- has_sources: true
  method: derived
  name: JobsPipe Finops
  primary_unit: ''
  service_category: ''
  slug: jobspipe-finops
  template: true
image: https://jobspipe.dev/opengraph-image?b21373484c707b8f
json_schemas:
- name: AgenticSearchResponse
  property_count: 2
  slug: jobspipe-agentic-search-response
- name: CompanyObject
  property_count: 11
  slug: jobspipe-company-object
- name: CompanySearchRequest
  property_count: 18
  slug: jobspipe-company-search-request
- name: EnrichEmailRequest
  property_count: 1
  slug: jobspipe-enrich-email-request
- name: EnrichPhoneRequest
  property_count: 1
  slug: jobspipe-enrich-phone-request
- name: EnrichResponse
  property_count: 3
  slug: jobspipe-enrich-response
- name: InsightBenchmarkRequest
  property_count: 5
  slug: jobspipe-insight-benchmark-request
- name: InsightCompensationResponse
  property_count: 9
  slug: jobspipe-insight-compensation-response
- name: JobSearchRequest
  property_count: 57
  slug: jobspipe-job-search-request
- name: JobSearchResponse
  property_count: 2
  slug: jobspipe-job-search-response
- name: LayoffsResponse
  property_count: 2
  slug: jobspipe-layoffs-response
- name: LiveBoardRequest
  property_count: 4
  slug: jobspipe-live-board-request
- name: LiveFetchResponse
  property_count: 3
  slug: jobspipe-live-fetch-response
- name: LiveSearchRequest
  property_count: 6
  slug: jobspipe-live-search-request
- name: LiveSourcesResponse
  property_count: 1
  slug: jobspipe-live-sources-response
- name: StackScanRequest
  property_count: 2
  slug: jobspipe-stack-scan-request
- name: StackScanResponse
  property_count: 4
  slug: jobspipe-stack-scan-response
- name: TechnologyDetailResponse
  property_count: 12
  slug: jobspipe-technology-detail-response
jsonld:
- class_count: 33
  name: Jobspipe Context
  property_count: 238
  slug: jobspipe-context
layout: provider
mcp_servers:
- description: ''
  name: JobsPipe MCP Server
  slug: mcp
- description: Remote MCP server at jobspipe.dev.
  name: JobsPipe MCP Server
  slug: jobspipe-mcp-yml
modified: '2026-10-02'
name: JobsPipe
nav: Providers
network: true
overview: 'JobsPipe publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Account API, Billing API, Companies API, and 9 more. Tagged areas include Company, Job, Data, Hiring, and JobsAPI.


  The JobsPipe catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  JobsPipe''s developer surface includes changelog, sandbox, authentication, getting-started guide, API reference, SDKs, CLI, and 108 more developer resources.'
plans:
- name: JobsPipe Plans Pricing
  plan_count: 3
  slug: jobspipe-plans-pricing
- name: JobsPipe Price Estimates
  plan_count: 0
  slug: jobspipe-price-estimates
random_paper: 20
rate_limits:
- limit_count: 7
  name: JobsPipe Rate Limits
  slug: jobspipe-rate-limits
rules:
- authorship: provider
  effective_rule_count: 52
  extends:
  - spectral:oas
  name: JobsPipe API Rules
  rule_count: 11
  severity_counts:
    error: 5
    hint: 0
    info: 2
    warn: 4
  slug: jobspipe-rules
score:
  band: exemplar
  composite: 100.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 10.74
      facet: regulatory
      mean: 15.1
      score: 86.7
      weight: 0.15
    - against: peer mean
      contribution: 9.29
      facet: upsert
      mean: 7.06
      score: 100.0
      weight: 0.1
    base: 89.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 109.91
  coverage:
    artifact_dirs: 46
    catalog_earned: 108.0
    catalog_earned_first_party: 47.0
    catalog_gap: 7.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 91.5
    contract_governance: 100.0
    contract_quality: 82.5
    developer_ergonomics: 90.1
    discoverability: 91.7
    operational_transparency: 90.5
  previous_composite: 100.0
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 83.3
      total: 12
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 86.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 100.0
screenshot: https://apis.io/screenshots/jobspipe/jobspipe-2026-10-11T105939.png
security:
- kind: authentication
  name: JobsPipe Authentication
  slug: jobspipe-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: JobsPipe Domain Security
  slug: jobspipe-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: JobsPipe Vulnerability Disclosure
  slug: jobspipe-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: JobsPipe Trust Center
  slug: jobspipe-trust-center
  summary_line: GDPR
skill_count: 2
skills:
- name: jobspipe-companies-tech-stack
  slug: jobspipe-companies-tech-stack
  url: https://artifacts.apis.io/jobspipe/skills/jobspipe-companies-tech-stack.md
- name: jobspipe-labour-market-insights
  slug: jobspipe-labour-market-insights
  url: https://artifacts.apis.io/jobspipe/skills/jobspipe-labour-market-insights.md
slug: jobspipe
tags:
- Company
- Job
- Data
- Hiring
- JobsAPI
website: https://jobspipe.dev
---
