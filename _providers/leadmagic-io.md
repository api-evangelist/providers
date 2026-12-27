---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
    cli: false
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: partial
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 64.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 45
  human_in_the_loop: 7
  name: leadmagic-io Agentic Access
  operation_count: 92
  slug: leadmagic-io-agentic-access
  summary_line: 92 operations · 45 acting · 7 human-in-the-loop
api_count: 2
apis:
- description: LeadMagic provides a B2B data enrichment API that transforms incomplete lead information into verified work emails, mobile numbers, company data, and buying signals. The platform offers email validati
  name: LeadMagic B2B Enrichment API
  slug: leadmagic-enrichment-api
- baseURL: https://api.leadmagic.io
  baseurl_source: declared
  description: Search advertising data across platforms
  name: leadmagic-io Ads Data API
  phrasing_intents:
  - id: google-ads-search
    intent: Search a company's Google Ads
    question: What Google Ads are a company running?
  - id: meta-ads-search
    intent: Search a company's Meta Ads
    question: What Meta Ads is a company running?
  - id: b2b-ads-search
    intent: Search B2B ads by company
    question: Which B2B ads does a company run?
  - id: b2b-ad-details
    intent: Get details of a B2B ad
    question: What are the details of a specific B2B ad?
  phrasing_ops: 4
  slug: leadmagic-io-ads-data-api
- baseURL: https://api.leadmagic.io
  baseurl_source: declared
  description: Monitor your API usage with comprehensive analytics endpoints (FREE - no credits consumed)
  name: leadmagic-io Analytics API
  phrasing_intents:
  - id: analytics-dashboard
    intent: Get a real-time usage snapshot
    question: How many credits have I used so far today?
  - id: analytics-usage
    intent: Summarize daily usage
    question: How many requests and credits did I use each day?
  - id: analytics-products
    intent: Break down usage by product
    question: Which product used the most credits last week?
  - id: analytics-credits
    intent: Show credit consumption history
    question: How have my credits been consumed day by day?
  - id: analytics-summary
    intent: Get lifetime account statistics
    question: What are my lifetime totals for requests and credits?
  - id: analytics-daily
    intent: Get detailed daily metrics
    question: What are the performance metrics for each day?
  - id: analytics-day
    intent: Break down usage for one day
    question: How did each product perform on a specific day?
  phrasing_ops: 7
  slug: leadmagic-io-analytics-api
- baseURL: https://api.leadmagic.io
  baseurl_source: declared
  description: Campaign-oriented batch enrichment with budgets, clients, suppression lists, and webhooks
  name: leadmagic-io Batch API
  phrasing_intents:
  - id: batch-list
    intent: List enrichment batches
    question: Which enrichment batches has my organization submitted?
  - id: batch-submit
    intent: Submit a mixed-product enrichment batch
    question: How do I send a batch of enrichment requests across several products at once?
  - id: batch-status
    intent: Check a mixed-product batch's status
    question: Has my mixed-product enrichment batch finished yet?
  - id: batch-update
    intent: Update a batch's metadata or client
    question: Can I change the client a batch is associated with after it's submitted?
  - id: batch-campaign-metrics
    intent: Get usage metrics for a campaign
    question: How many batches and how much did a campaign cost overall?
  - id: batch-client-list
    intent: List batch clients
    question: Which clients have I set up for segmenting batch work?
  - id: batch-client-create
    intent: Create a batch client
    question: How do I create a client record so I can group batches by client?
  - id: batch-client-metrics
    intent: Get usage metrics for a client
    question: How many batches has a particular client used, and what was their success rate?
  phrasing_ops: 12
  slug: leadmagic-io-batch-api
- baseURL: https://api.leadmagic.io
  baseurl_source: declared
  conformant_ops: 0
  description: Submit and manage bulk enrichment jobs for processing CSV files at scale
  name: leadmagic-io Bulk Jobs API
  phrasing_intents:
  - id: bulk-submit
    intent: Submit a batch of leads for enrichment
    question: How do I bulk enrich a list of company emails or phone numbers?
  - id: bulk-job-list
    intent: List my bulk enrichment jobs
    question: What bulk jobs have I submitted recently?
  - id: bulk-job-status
    intent: Check the status of one bulk job
    question: Has my bulk job finished processing yet?
  - id: bulk-job-review
    intent: Pause or resume a bulk job
    question: Can I pause a bulk job that is still queued or running?
  - id: bulk-job-results
    intent: Get the enriched results of a bulk job
    question: What were the results of my bulk enrichment job?
  - id: bulk-job-download
    intent: Download a bulk job's results as CSV
    question: Can I download all the results of a bulk job as a CSV file?
  - id: bulk-capabilities
    intent: Get the bulk enrichment capability manifest
    question: Which bulk enrichment products and tools does the bulk API support?
  - id: bulk-validate
    intent: Validate a bulk submission payload
    question: Can I check a bulk submission for errors without submitting it?
  phrasing_ops: 17
  slug: leadmagic-io-bulk-jobs-api
- baseURL: https://api.leadmagic.io
  baseurl_source: declared
  description: Discover company information and intelligence
  name: leadmagic-io Company Data API
  phrasing_intents:
  - id: company-search
    intent: Search companies by domain or name
    question: How do I find a company's funding and employee count by its website?
  - id: company-funding
    intent: Get a company's funding details
    question: What funding rounds has a company gone through?
  - id: competitors-search
    intent: Find a company's competitors
    question: Who are the main competitors of a given company?
  - id: technographics
    intent: Get a company's technology stack
    question: What software stack does a company use?
  - id: company-search-v3
    intent: Search companies with full filters
    question: How do I search companies with a full filter object?
  - id: company-lookalike-v3
    intent: Find lookalike companies
    question: Can I find companies similar to a seed company?
  - id: search-stats-v3
    intent: Get search coverage stats
    question: What does company search coverage look like across products?
  phrasing_ops: 7
  slug: leadmagic-io-company-data-api
- baseURL: https://api.leadmagic.io
  baseurl_source: declared
  description: Preview costs, manage credit budgets, and maintain suppression lists to control spend
  name: leadmagic-io Cost Control API
  phrasing_intents:
  - id: preview-cost-mixed
    intent: Preview the cost of a batch enrichment
    question: How many credits would a batch of enrichment records cost before I send them?
  - id: create-budget
    intent: Create a credit budget
    question: How do I cap how many credits a scope can spend?
  - id: list-budgets
    intent: List credit budgets
    question: What credit budgets are set up on my account?
  - id: budget-status
    intent: Check consumption status of all budgets
    question: How much of each credit budget have I used?
  - id: update-budget
    intent: Update a credit budget
    question: Can I raise the credit limit on an existing budget?
  - id: delete-budget
    intent: Delete a credit budget
    question: How do I remove a credit budget I no longer need?
  - id: create-suppression-list
    intent: Create a suppression list
    question: How do I stop enriching certain email addresses?
  - id: list-suppression-lists
    intent: List suppression lists
    question: Which suppression lists exist on my account?
  phrasing_ops: 12
  slug: leadmagic-io-cost-control-api
- baseURL: https://api.leadmagic.io
  baseurl_source: declared
  description: Manage and check your credit balance
  name: leadmagic-io Credits API
  phrasing_intents:
  - id: check-credits
    intent: Check my credit balance
    question: How many credits do I have left on my account?
  phrasing_ops: 1
  slug: leadmagic-io-credits-api
- baseURL: https://api.leadmagic.io
  baseurl_source: declared
  description: Search job listings and detect career changes
  name: leadmagic-io Jobs Data API
  phrasing_intents:
  - id: job-change-detector
    intent: Detect when someone has changed jobs
    question: How do I tell if a person has moved to a new company?
  - id: jobs-finder
    intent: Find jobs at a company
    question: How do I find jobs at a specific company?
  - id: job-search
    intent: Search jobs with title, company and location
    question: How do I search jobs by title and company?
  - id: search-stats-v3
    intent: Get coverage stats for Jobs, Company and People Search
    question: What does Jobs Search cover and how fresh is it?
  - id: job-search-alias
    intent: Find jobs by title, location or tags
    question: Can I find jobs by company type in the Jobs Finder API?
  - id: job-search-resolve
    intent: Resolve job search filters into canonical IDs
    question: How do I turn a company name into the canonical ID for job search?
  - id: job-search-companies
    intent: Autocomplete company names for job search
    question: How do I autocomplete company names for job search?
  - id: job-search-tags
    intent: Autocomplete job tags for job search
    question: How do I autocomplete job tags for job search?
  phrasing_ops: 21
  slug: leadmagic-io-jobs-data-api
- baseURL: https://api.leadmagic.io
  baseurl_source: declared
  description: Find and validate contact information for individuals
  name: leadmagic-io People Enrichment API
  phrasing_intents:
  - id: email-validation
    intent: Validate an email for deliverability and enrich it
    question: Is this email address deliverable and which company does it belong to?
  - id: email-finder
    intent: Find a person's work email by name and company
    question: How do I find a person's work email when I only know their name and company?
  - id: personal-email-finder
    intent: Get a person's personal email from their profile
    question: Can I get someone's personal email address from their professional profile?
  - id: b2b-profile-email
    intent: Get a person's work email from their profile
    question: How do I get a person's work email from their B2B profile URL?
  - id: profile-search
    intent: Get a person's full B2B profile
    question: What work history, education and certifications does a person have?
  - id: email-to-b2b-profile
    intent: Find a B2B person profile from an email
    question: Can I find a person's B2B profile from their work email?
  - id: mobile-finder
    intent: Find a person's mobile number from profile or email
    question: How do I find a person's mobile phone number?
  - id: role-finder
    intent: Find the person with a job title at a company
    question: Who holds a particular job title at a given company?
  phrasing_ops: 11
  slug: leadmagic-io-people-enrichment-api
artifact_total: 29
common:
- group: other
  href: https://artifacts.apis.io/leadmagic-io/capabilities/leadmagic-io-capability-edges.yml
  title: leadmagic-io Business Capability Map
  type: CapabilityMap
  url: capabilities/leadmagic-io-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/leadmagic-io/mcp/leadmagic-io-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/leadmagic-io-hosted-mcp.yml
- group: agent
  href: https://artifacts.apis.io/leadmagic-io/agentic-access/leadmagic-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/leadmagic-io-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/leadmagic-io/rules/leadmagic-io-rules.yml
  title: ''
  type: Spectral
  url: rules/leadmagic-io-rules.yml
- group: design
  href: https://artifacts.apis.io/leadmagic-io/json-ld/leadmagic-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/leadmagic-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/leadmagic-io/vocabulary/leadmagic-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/leadmagic-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/leadmagic-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/leadmagic-io/data-model/leadmagic-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/leadmagic-io-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://leadmagic.io/company/security
- group: auth
  href: https://artifacts.apis.io/leadmagic-io/authentication/leadmagic-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/leadmagic-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/leadmagic-io/errors/leadmagic-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/leadmagic-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/leadmagic-io/conformance/leadmagic-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/leadmagic-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/leadmagic-io/llms/leadmagic-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/leadmagic-io-llms.txt
- group: auth
  href: https://artifacts.apis.io/leadmagic-io/well-known/leadmagic-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/leadmagic-io-security.txt
- group: auth
  href: https://artifacts.apis.io/leadmagic-io/well-known/leadmagic-io-mcp-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/leadmagic-io-mcp-security.txt
- group: auth
  href: https://artifacts.apis.io/leadmagic-io/well-known/leadmagic-io-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/leadmagic-io-app-security.txt
- group: agent
  href: https://artifacts.apis.io/leadmagic-io/well-known/leadmagic-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/leadmagic-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/leadmagic-io/hosts/leadmagic-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/leadmagic-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/leadmagic-io/vendors/leadmagic-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/leadmagic-io-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://leadmagic.io/status
- group: auth
  title: ''
  type: Security
  url: https://leadmagic.io/company/security
- group: start
  title: ''
  type: Login
  url: https://leadmagic.io/sign-in
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.leadmagic.io`\n\n
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/LeadMagic
- group: auth
  href: https://artifacts.apis.io/leadmagic-io/security/leadmagic-io-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/leadmagic-io-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/leadmagic-io/security/leadmagic-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/leadmagic-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/leadmagic-io/security/leadmagic-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/leadmagic-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://leadmagic.io/
- group: docs
  title: ''
  type: Documentation
  url: https://leadmagic.io/docs/v1/introduction
- group: docs
  title: ''
  type: APIReference
  url: https://leadmagic.io/docs/v1/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://leadmagic.io/docs/v1/introduction
- group: operate
  title: ''
  type: Support
  url: mailto:support@leadmagic.io
- group: company
  title: ''
  type: Blog
  url: https://leadmagic.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://leadmagic.io/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://leadmagic.io/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://leadmagic.io/legal/privacy
- group: commercial
  href: https://artifacts.apis.io/leadmagic-io/terms/leadmagic-io-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/leadmagic-io-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/leadmagic-io/privacy/leadmagic-io-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/leadmagic-io-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/leadmagic-io/eligibility/leadmagic-io-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/leadmagic-io-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/leadmagic-io/ai-preferences/leadmagic-io-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/leadmagic-io-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/leadmagic-io/data-license/leadmagic-io-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/leadmagic-io-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/leadmagic/gtm-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/leadmagic/leadmagic-claude-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/leadmagic/leadmagic-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/leadmagic/leadmagic-cursor-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/leadmagic/leadmagic-grok
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/leadmagic/leadmagic-openai
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://leadmagic.io/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://leadmagic.io/.well-known/skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.leadmagic.io/.well-known/skills/index.json
created: '2026-10-30'
description: LeadMagic provides a B2B data enrichment API that transforms incomplete lead information into verified work emails, mobile numbers, company data, and buying signals. The platform offers email validation, email finding, profile search, company intelligence, and other enrichment services to help sales teams improve outreach. It operates via a RESTful API hosted at https://api.leadmagic.io, with comprehensive documentation at https://leadmagic.io/docs/v1/introduction. The service emphasizes accuracy, real-time verification, and flexible pricing plans, and includes rate-limit guidelines and support contact.
image: https://leadmagic.io/logo/icon.svg
json_schemas:
- name: Budget
  property_count: 7
  slug: leadmagic-io-budget
- name: BulkSubmissionRequest
  property_count: 14
  slug: leadmagic-io-bulk-submission-request
- name: BulkSubmissionResponse
  property_count: 19
  slug: leadmagic-io-bulk-submission-response
- name: EmployeeFinderMessages
  property_count: 0
  slug: leadmagic-io-employee-finder-messages
- name: JobDetailResponse
  property_count: 23
  slug: leadmagic-io-job-detail-response
- name: PreviewCostRequest
  property_count: 5
  slug: leadmagic-io-preview-cost-request
- name: PreviewCostResponse
  property_count: 7
  slug: leadmagic-io-preview-cost-response
jsonld:
- class_count: 32
  name: Leadmagic Io Context
  property_count: 120
  slug: leadmagic-io-context
layout: provider
modified: '2026-10-30'
name: leadmagic-io
nav: Providers
network: true
overview: 'leadmagic-io publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Ads Data API, Analytics API, Batch API, and 7 more. Tagged areas include B2B, Data Enrichment, Lead Generation, Email Verification, and Company Intelligence.


  The leadmagic-io catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  leadmagic-io''s developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, pricing, and 43 more developer resources.'
plans:
- name: leadmagic-io Plans Pricing
  plan_count: 0
  slug: leadmagic-io-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 0
  name: leadmagic-io Rate Limits
  slug: leadmagic-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 58
  extends:
  - spectral:oas
  name: leadmagic-io API Rules
  rule_count: 17
  severity_counts:
    error: 11
    hint: 0
    info: 4
    warn: 2
  slug: leadmagic-io-rules
score:
  band: strong
  composite: 60.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.4
      facet: regulatory
      mean: 15.1
      score: 37.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 57.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.52
  coverage:
    artifact_dirs: 44
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 22.0
    contract_quality: 74.9
    developer_ergonomics: 57.4
    discoverability: 85.0
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 60.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 37.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/leadmagic-io/leadmagic-io-2026-11-03T134748.png
security:
- kind: authentication
  name: leadmagic-io Authentication
  slug: leadmagic-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: leadmagic-io Domain Security
  slug: leadmagic-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: leadmagic-io Vulnerability Disclosure
  slug: leadmagic-io-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: leadmagic-io Trust Center
  slug: leadmagic-io-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
skill_count: 3
skills:
- name: company-search
  slug: leadmagic-io-company-search
  url: https://artifacts.apis.io/leadmagic-io/skills/leadmagic-io-company-search.md
- name: email-finder
  slug: leadmagic-io-email-finder
  url: https://artifacts.apis.io/leadmagic-io/skills/leadmagic-io-email-finder.md
- name: email-validation
  slug: leadmagic-io-email-validation
  url: https://artifacts.apis.io/leadmagic-io/skills/leadmagic-io-email-validation.md
slug: leadmagic-io
tags:
- B2B
- Data Enrichment
- Lead Generation
- Email Verification
- Company Intelligence
website: https://leadmagic.io/
---
