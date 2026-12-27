---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid · Open access
  onboarding: open
  pricing: paid
  public: true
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
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 50.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://www.getonbrd.com/api/v0/
  baseurl_source: declared
  description: Job applications management
  name: Get On Board Applications API
  phrasing_intents:
  - id: listApplications
    intent: List applications
    question: How do I see all applications for a hiring process?
  - id: createApplication
    intent: Apply a candidate to a job
    question: How do I submit a candidate's application to a job?
  - id: listApplicationDiscardReasons
    intent: List reasons to discard applications
    question: What reasons can I give when discarding an application?
  - id: moveApplicationPhase
    intent: Move an application to another phase
    question: How do I advance an application to the next hiring phase?
  - id: retrieveApplication
    intent: Get an application
    question: How do I look up one application's details?
  - id: updateApplication
    intent: Update an application
    question: How do I edit a candidate's application?
  phrasing_ops: 6
  slug: get-on-board-applications-api
- baseURL: https://www.getonbrd.com/api/v0/
  baseurl_source: declared
  description: Token-based authentication
  name: Get On Board Authentication API
  phrasing_intents:
  - id: refreshAuthToken
    intent: Exchange a refresh token for a new JWT
    question: How do I get a fresh short-lived JWT after my current one expired?
  phrasing_ops: 1
  slug: get-on-board-authentication-api
- baseURL: https://www.getonbrd.com/api/v0/
  baseurl_source: declared
  description: Private board integration
  name: Get On Board+ API
  phrasing_intents:
  - id: removeBoardProfessionals
    intent: Enqueue removal of professionals from the whitelist
    question: How do I remove a developer from the Board+ whitelist?
  - id: retrieveBoardProfessional
    intent: Check whether a professional is on the Board+ whitelist
    question: Is a given email address on the Board+ whitelist?
  - id: whitelistBoardProfessionals
    intent: Enqueue Board+ whitelisting for professionals
    question: How do I add a developer to the Board+ whitelist?
  phrasing_ops: 3
  slug: get-on-board-board-api
- baseURL: https://www.getonbrd.com/api/v0/
  baseurl_source: declared
  conformant_ops: 1
  description: Job categories
  name: Get On Board Categories API
  phrasing_intents:
  - id: listCategories
    intent: List job categories
    question: What job categories are available on Get on Board?
  - id: listCategoryJobs
    intent: List jobs in a category
    question: Which jobs are listed under a particular category?
  phrasing_ops: 2
  slug: get-on-board-categories-api
- baseURL: https://www.getonbrd.com/api/v0/
  baseurl_source: declared
  conformant_ops: 0
  description: Company profiles and their jobs
  name: Get On Board Companies API
  phrasing_intents:
  - id: listCompanies
    intent: List companies
    question: Which companies are hiring on Get on Board?
  - id: listCompanyJobs
    intent: List a company's jobs
    question: What jobs does a specific company have open?
  - id: retrieveCompany
    intent: Get a company's details
    question: How do I see the profile of one company?
  phrasing_ops: 3
  slug: get-on-board-companies-api
- baseURL: https://www.getonbrd.com/api/v0/
  baseurl_source: declared
  description: Post jobs under your client companies' brands from a single account. A company shell is a lightweight public company profile (name, logo, description, its own `/companies/<slug>` page) owned by your p
  name: Get On Board Company shells API
  phrasing_intents:
  - id: listCompanyShells
    intent: List company shells
    question: Which company shells are registered in Get on Board?
  - id: createCompanyShell
    intent: Create a company shell
    question: How do I register a new company shell?
  - id: retrieveCompanyShell
    intent: Get a company shell
    question: What details are stored for one company shell?
  - id: updateCompanyShell
    intent: Update a company shell
    question: How do I edit an existing company shell?
  phrasing_ops: 4
  slug: get-on-board-company-shells-api
- baseURL: https://www.getonbrd.com/api/v0/
  baseurl_source: declared
  conformant_ops: 1
  description: Available countries
  name: Get On Board Countries API
  phrasing_intents:
  - id: listCountries
    intent: List countries
    question: Which countries are available on Get on Board?
  phrasing_ops: 1
  slug: get-on-board-countries-api
- baseURL: https://www.getonbrd.com/api/v0/
  baseurl_source: declared
  conformant_ops: 0
  description: Company headcount ranges
  name: Get On Board Headcounts API
  phrasing_intents:
  - id: listHeadcounts
    intent: List headcount requests
    question: What headcount requests have been submitted?
  phrasing_ops: 1
  slug: get-on-board-headcounts-api
- baseURL: https://www.getonbrd.com/api/v0/
  baseurl_source: declared
  conformant_ops: 1
  description: Industry classifications
  name: Get On Board Industries API
  phrasing_intents:
  - id: listIndustries
    intent: List industries
    question: What industries are available for tech roles?
  phrasing_ops: 1
  slug: get-on-board-industries-api
- baseURL: https://www.getonbrd.com/api/v0/
  baseurl_source: declared
  description: Market insights and analytics
  name: Get On Board Insights API
  phrasing_intents:
  - id: retrieveInsight
    intent: Get a talent insight
    question: What does a talent insight say about a given year?
  phrasing_ops: 1
  slug: get-on-board-insights-api
- baseURL: https://www.getonbrd.com/api/v0/
  baseurl_source: declared
  description: Job posting CRUD operations
  name: Get On Board Jobs API
  phrasing_intents:
  - id: listCompanyPrivateJobs
    intent: List my company's private jobs
    question: Which private jobs have I posted for my company?
  - id: createCompanyPrivateJob
    intent: Create a private job
    question: How do I post a new private job for my company?
  - id: deleteCompanyPrivateJob
    intent: Delete a private job
    question: How do I delete a private job I no longer need?
  - id: retrieveCompanyPrivateJob
    intent: Get a private job
    question: What are the details of one private job?
  - id: updateCompanyPrivateJob
    intent: Update a private company job
    question: How do I change the title or description of a job I posted?
  - id: listJobProcesses
    intent: List the hiring processes for a job
    question: What hiring processes exist for a given job?
  - id: publishCompanyPrivateJob
    intent: Republish a private job
    question: How do I republish a private job that was unpublished?
  - id: deleteJobQuestion
    intent: Delete a screening question from a job
    question: Can I remove a screening question from a private job?
  phrasing_ops: 10
  slug: get-on-board-jobs-api
- baseURL: https://www.getonbrd.com/api/v0/
  baseurl_source: declared
  description: Job matching for professionals
  name: Get On Board Matching API
  phrasing_intents:
  - id: listMatchingJobs
    intent: List jobs that match my profile
    question: Which jobs on Get on Board match my skills and location?
  phrasing_ops: 1
  slug: get-on-board-matching-api
- baseURL: https://www.getonbrd.com/api/v0/
  baseurl_source: declared
  conformant_ops: 1
  description: Employment modality reference data (full-time, part-time, freelance, etc.)
  name: Get On Board Modalities API
  phrasing_intents:
  - id: listModalities
    intent: List hiring modalities
    question: What hiring modalities does Get on Board support?
  phrasing_ops: 1
  slug: get-on-board-modalities-api
- baseURL: https://www.getonbrd.com/api/v0/
  baseurl_source: declared
  conformant_ops: 1
  description: Job perks and benefits
  name: Get On Board Perks API
  phrasing_intents:
  - id: listPerks
    intent: List perks
    question: What perks are available to new hires?
  phrasing_ops: 1
  slug: get-on-board-perks-api
- baseURL: https://www.getonbrd.com/api/v0/
  baseurl_source: declared
  description: Hiring process management
  name: Get On Board Processes API
  phrasing_intents:
  - id: listProcesses
    intent: List hiring processes
    question: Which hiring processes are available?
  - id: retrieveProcess
    intent: Get a hiring process
    question: What are the details of one hiring process?
  - id: listProcessPhases
    intent: List the phases of a hiring process
    question: What phases make up a hiring process?
  phrasing_ops: 3
  slug: get-on-board-processes-api
- baseURL: https://www.getonbrd.com/api/v0/
  baseurl_source: declared
  description: Professional profiles within processes
  name: Get On Board Professionals API
  phrasing_intents:
  - id: listProfessionals
    intent: List professionals in a hiring process
    question: Which developers are in a particular hiring process?
  - id: retrieveProfessional
    intent: Get one professional's profile
    question: What are the skills and experience of a specific developer?
  phrasing_ops: 2
  slug: get-on-board-professionals-api
- baseURL: https://www.getonbrd.com/api/v0/
  baseurl_source: declared
  conformant_ops: 2
  description: Geographic regions
  name: Get On Board Regions API
  phrasing_intents:
  - id: listRegions
    intent: List recruitment regions
    question: Which regions does Get on Board cover for tech recruitment?
  - id: retrieveRegion
    intent: Get a recruitment region
    question: What does a single region's profile include?
  phrasing_ops: 2
  slug: get-on-board-regions-api
- baseURL: https://www.getonbrd.com/api/v0/
  baseurl_source: declared
  description: Full-text job search
  name: Get On Board Search API
  phrasing_intents:
  - id: searchJobs
    intent: Search tech jobs in Latin America
    question: Which tech jobs are hiring in Latin America?
  phrasing_ops: 1
  slug: get-on-board-search-api
- baseURL: https://www.getonbrd.com/api/v0/
  baseurl_source: declared
  conformant_ops: 1
  description: Seniority levels
  name: Get On Board Seniorities API
  phrasing_intents:
  - id: listSeniorities
    intent: List job seniority levels
    question: What seniority levels are available for jobs on Get on Board?
  phrasing_ops: 1
  slug: get-on-board-seniorities-api
- baseURL: https://www.getonbrd.com/api/v0/
  baseurl_source: declared
  conformant_ops: 2
  description: Skill and technology tags
  name: Get On Board Tags API
  phrasing_intents:
  - id: listTags
    intent: List job tags
    question: What tags are used to group jobs on Get on Board?
  - id: retrieveTag
    intent: Get a job tag
    question: What does a single job tag contain?
  - id: listTagJobs
    intent: List jobs for a tag
    question: Which jobs are tagged with a given tag?
  phrasing_ops: 3
  slug: get-on-board-tags-api
- baseURL: https://www.getonbrd.com/api/v0/
  baseurl_source: declared
  conformant_ops: 1
  description: Cities with active job markets
  name: Get On Board Tenant Cities API
  phrasing_intents:
  - id: listTenantCities
    intent: List cities available to tenants
    question: Which cities are available for tenants to apply to?
  phrasing_ops: 1
  slug: get-on-board-tenant-cities-api
- baseURL: https://www.getonbrd.com/api/v0/
  baseurl_source: declared
  description: Webhook endpoints and events
  name: Get On Board Webhooks API
  phrasing_intents:
  - id: listWebhookEndpoints
    intent: List webhook endpoints
    question: Which webhook endpoints have I subscribed to?
  - id: createWebhookEndpoint
    intent: Create a webhook endpoint
    question: How do I start receiving webhook notifications for job events?
  - id: deleteWebhookEndpoint
    intent: Delete a webhook endpoint
    question: How do I stop a webhook endpoint from sending notifications?
  - id: retrieveWebhookEndpoint
    intent: Get a webhook endpoint
    question: What URL and events does a specific webhook endpoint use?
  - id: updateWebhookEndpoint
    intent: Update a webhook endpoint
    question: Can I change the URL or events of an existing webhook endpoint?
  - id: listWebhookEvents
    intent: List webhook events
    question: Which events can I subscribe a webhook to?
  phrasing_ops: 6
  slug: get-on-board-webhooks-api
artifact_total: 55
asyncapis:
- description: ''
  name: Get On Board Webhooks
  slug: get-on-board-webhooks
collections:
- collection_type: open
  name: Get on Board Applications API
  slug: open-get-on-board-applications-api
- collection_type: open
  name: Get on Board Applications Authentication API
  slug: open-get-on-board-authentication-api
- collection_type: open
  name: Get on Board Applications Board+ API
  slug: open-get-on-board-board-api
- collection_type: open
  name: Get on Board Applications Categories API
  slug: open-get-on-board-categories-api
- collection_type: open
  name: Get on Board Applications Companies API
  slug: open-get-on-board-companies-api
- collection_type: open
  name: Get on Board Applications Company shells API
  slug: open-get-on-board-company-shells-api
- collection_type: open
  name: Get on Board Applications Countries API
  slug: open-get-on-board-countries-api
- collection_type: open
  name: Get on Board Applications Headcounts API
  slug: open-get-on-board-headcounts-api
- collection_type: open
  name: Get on Board Applications Industries API
  slug: open-get-on-board-industries-api
- collection_type: open
  name: Get on Board Applications Insights API
  slug: open-get-on-board-insights-api
- collection_type: open
  name: Get on Board Applications Jobs API
  slug: open-get-on-board-jobs-api
- collection_type: open
  name: Get on Board Applications Matching API
  slug: open-get-on-board-matching-api
- collection_type: open
  name: Get on Board Applications Modalities API
  slug: open-get-on-board-modalities-api
- collection_type: open
  name: Get on Board Applications Perks API
  slug: open-get-on-board-perks-api
- collection_type: open
  name: Get on Board Applications Processes API
  slug: open-get-on-board-processes-api
- collection_type: open
  name: Get on Board Applications Professionals API
  slug: open-get-on-board-professionals-api
- collection_type: open
  name: Get on Board Applications Regions API
  slug: open-get-on-board-regions-api
- collection_type: open
  name: Get on Board Applications Search API
  slug: open-get-on-board-search-api
- collection_type: open
  name: Get on Board Applications Seniorities API
  slug: open-get-on-board-seniorities-api
- collection_type: open
  name: Get on Board Applications Tags API
  slug: open-get-on-board-tags-api
- collection_type: open
  name: Get on Board Applications Tenant Cities API
  slug: open-get-on-board-tenant-cities-api
- collection_type: open
  name: Get on Board Applications Webhooks API
  slug: open-get-on-board-webhooks-api
common:
- group: agent
  href: https://artifacts.apis.io/get-on-board/mcp/get-on-board-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/get-on-board-hosted-mcp.yml
- group: commercial
  href: https://artifacts.apis.io/get-on-board/plans/get-on-board-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/get-on-board-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/get-on-board/capabilities/get-on-board-capability-edges.yml
  title: Get On Board Business Capability Map
  type: CapabilityMap
  url: capabilities/get-on-board-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/get-on-board/overlays/get-on-board-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/get-on-board-openapi-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://getonbrd.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.getonbrd.com/api-doc.html
- group: docs
  title: ''
  type: APIReference
  url: https://www.getonbrd.com/api-doc.html
- group: company
  title: ''
  type: Blog
  url: https://www.getonbrd.com/blog/posts
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/getonbrd
- group: commercial
  title: ''
  type: Pricing
  url: https://www.getonbrd.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.getonbrd.com/companies/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.getonbrd.com/pages/get-on-board-terms-and-conditions-agreement
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.getonbrd.com/about/privacy
- group: operate
  title: ''
  type: Support
  url: mailto:team@getonbrd.com
- group: agent
  href: https://artifacts.apis.io/get-on-board/llms/get-on-board-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/get-on-board-llms.txt
- group: agent
  href: https://artifacts.apis.io/get-on-board/well-known/get-on-board-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/get-on-board-well-known.yml
- group: auth
  href: https://artifacts.apis.io/get-on-board/well-known/get-on-board-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/get-on-board-security.txt
- group: build
  href: https://artifacts.apis.io/get-on-board/packages/get-on-board-packages.yml
  title: ''
  type: Packages
  url: packages/get-on-board-packages.yml
- group: build
  href: https://artifacts.apis.io/get-on-board/packages/get-on-board-packages.yml
  title: ''
  type: SDKs
  url: packages/get-on-board-packages.yml
- group: start
  href: https://artifacts.apis.io/get-on-board/sandbox/get-on-board-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/get-on-board-sandbox.yml
- group: design
  href: https://artifacts.apis.io/get-on-board/conventions/get-on-board-conventions.yml
  title: ''
  type: Conventions
  url: conventions/get-on-board-conventions.yml
- group: design
  href: https://artifacts.apis.io/get-on-board/errors/get-on-board-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/get-on-board-problem-types.yml
- group: design
  href: https://artifacts.apis.io/get-on-board/conformance/get-on-board-conformance.yml
  title: ''
  type: Conformance
  url: conformance/get-on-board-conformance.yml
- group: design
  href: https://artifacts.apis.io/get-on-board/lifecycle/get-on-board-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/get-on-board-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/get-on-board/mcp/get-on-board-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/get-on-board-mcp.yml
- group: design
  href: https://artifacts.apis.io/get-on-board/data-model/get-on-board-data-model.yml
  title: ''
  type: DataModel
  url: data-model/get-on-board-data-model.yml
- group: design
  href: https://artifacts.apis.io/get-on-board/asyncapi/get-on-board-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/get-on-board-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/get-on-board/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/get-on-board/authentication/get-on-board-authentication.yml
  title: ''
  type: Authentication
  url: authentication/get-on-board-authentication.yml
- group: auth
  title: ''
  type: Security
  url: https://www.getonbrd.com/.well-known/security.txt
- group: auth
  href: https://artifacts.apis.io/get-on-board/security/get-on-board-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/get-on-board-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/get-on-board/security/get-on-board-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/get-on-board-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/get-on-board/terms/get-on-board-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/get-on-board-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/get-on-board/privacy/get-on-board-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/get-on-board-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/get-on-board/eligibility/get-on-board-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/get-on-board-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/get-on-board/ai-preferences/get-on-board-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/get-on-board-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/get-on-board/data-license/get-on-board-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/get-on-board-data-license.yml
created: '2026-07-17'
description: Get on Board (getonbrd.com) is the leading tech-recruitment platform and applicant tracking system (ATS) for Latin America, connecting companies with a talent database of 1M+ technology professionals. Companies post jobs, run structured hiring processes, and access candidate profiles. Get on Board publishes a public REST API (v0) with an OpenAPI 3.0 specification, a sandbox environment, outbound webhooks, and a first-party Ruby client library. The public API exposes job categories, company profiles, published jobs, and a job search endpoint with no authentication; a private Companies API (API-key authenticated, subscription-gated) covers jobs, applications, hiring processes, professionals, company shells, and webhook management. Surfaced as a portfolio company of 500 Global and enriched by the API Evangelist pipeline.
finops:
- has_sources: true
  method: derived
  name: Get On Board Finops
  primary_unit: job
  service_category: ''
  slug: get-on-board-finops
  template: false
image: https://d2dgum4gsvdsrq.cloudfront.net/assets/og_images/og-image-4d63c74882f757bdb9589139bc6475e094fec168aeba32184c24b0f5a8de8a35.png
layout: provider
modified: '2026-09-16'
name: Get On Board
nav: Providers
network: true
overview: 'Get On Board publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 22 APIs, including Applications API, Authentication API, Get On Board+ API, and 19 more. Tagged areas include Company, Recruiting, Job, Hiring, and Applicant Tracking.


  The Get On Board catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Get On Board''s developer surface includes documentation, API reference, engineering blog, pricing, signup flow, support, sandbox, and 30 more developer resources.'
plans:
- name: Get On Board Plans Pricing
  plan_count: 14
  slug: get-on-board-plans-pricing
- name: Get On Board Price Estimates
  plan_count: 0
  slug: get-on-board-price-estimates
random_paper: 31
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Get On Board API Rules
  rule_count: 53
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 7
  slug: get-on-board-rules
score:
  band: developing
  composite: 54.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.37
      facet: regulatory
      mean: 15.1
      score: 30.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.06
  coverage:
    artifact_dirs: 37
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 18.2
    contract_quality: 55.3
    developer_ergonomics: 50.6
    discoverability: 75.0
    operational_transparency: 16.7
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 54.1
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 22
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/get-on-board/get-on-board-2026-07-25T215711.png
security:
- kind: authentication
  name: Get On Board Authentication
  slug: get-on-board-authentication
  summary_line: http · 3 schemes
- kind: domain-security
  name: Get On Board Domain Security
  slug: get-on-board-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Get On Board Vulnerability Disclosure
  slug: get-on-board-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: Post a job and manage the hiring pipeline
  slug: get-on-board-post-job-and-manage-pipeline
  url: https://artifacts.apis.io/get-on-board/skills/get-on-board-post-job-and-manage-pipeline.md
- name: Search tech jobs on Get on Board
  slug: get-on-board-search-jobs
  url: https://artifacts.apis.io/get-on-board/skills/get-on-board-search-jobs.md
- name: Subscribe to Get on Board webhooks
  slug: get-on-board-subscribe-webhooks
  url: https://artifacts.apis.io/get-on-board/skills/get-on-board-subscribe-webhooks.md
slug: get-on-board
tags:
- Company
- Recruiting
- Job
- Hiring
- Applicant Tracking
- Talent
- Developers
- Latin America
website: https://getonbrd.com
---
