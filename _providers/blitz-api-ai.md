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
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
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
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 51.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 27
  human_in_the_loop: 0
  name: blitz-api-ai Agentic Access
  operation_count: 40
  slug: blitz-api-ai-agentic-access
  summary_line: 40 operations · 27 acting
api_count: 2
apis:
- baseURL: https://agents.blitz-api.ai
  baseurl_source: declared
  description: The Account API from blitz-api-ai — 1 operation(s) for account.
  name: blitz-api-ai Account API
  phrasing_intents:
  - id: getV2AccountKey-info
    intent: Get my API key details
    question: What are the details of my current API key?
  phrasing_ops: 1
  slug: blitz-api-ai-account-api
- baseURL: https://agents.blitz-api.ai
  baseurl_source: declared
  description: The Changelog API from blitz-api-ai — 1 operation(s) for changelog.
  name: blitz-api-ai Changelog API
  phrasing_intents:
  - id: getChangelog
    intent: Read the Blitz API changelog
    question: What changes have been made to the Blitz API recently?
  phrasing_ops: 1
  slug: blitz-api-ai-changelog-api
- baseURL: https://agents.blitz-api.ai
  baseurl_source: declared
  description: The Company API from blitz-api-ai — 2 operation(s) for company.
  name: blitz-api-ai Company API
  phrasing_intents:
  - id: postV2CompanyTamByJobs
    intent: Find companies hiring for a job
    question: Which companies are hiring for a particular job title?
  - id: postV2CompanyTamByPeople
    intent: Estimate total addressable market by people
    question: Which companies employ people matching a job title?
  phrasing_ops: 2
  slug: blitz-api-ai-company-api
- baseURL: https://agents.blitz-api.ai
  baseurl_source: declared
  description: The Company Enrichment API from blitz-api-ai — 5 operation(s) for company enrichment.
  name: blitz-api-ai Company Enrichment API
  phrasing_intents:
  - id: postV2EnrichmentDomain-to-linkedin
    intent: Find a company's LinkedIn URL from its domain
    question: How do I find the LinkedIn URL of a company from its website domain?
  - id: postV2EnrichmentLinkedin-to-domain
    intent: Find a company's website domain from its LinkedIn URL
    question: How do I get a company's website domain from its LinkedIn URL?
  - id: postV2EnrichmentCompany
    intent: Enrich a company from its LinkedIn URL
    question: How do I get company details from a LinkedIn URL?
  - id: postV2EnrichmentCompany-distribution-by-country
    intent: Count a company's employees by country
    question: How many employees does a company have in each country?
  - id: postV2EnrichmentCompany-distribution-by-department
    intent: Count a company's employees by department
    question: Which departments make up a company's workforce?
  phrasing_ops: 5
  slug: blitz-api-ai-company-enrichment-api
- baseURL: https://agents.blitz-api.ai
  baseurl_source: declared
  description: The Company Search API from blitz-api-ai — 3 operation(s) for company search.
  name: blitz-api-ai Company Search API
  phrasing_intents:
  - id: postV2SearchCompanies
    intent: Find companies matching criteria
    question: How do I find companies matching a name or industry?
  - id: postV2CompanyTam-by-jobs
    intent: Estimate total addressable market by jobs
    question: Which companies are hiring for a given job title?
  - id: postV2CompanyTam-by-people
    intent: Estimate total addressable market by employees
    question: Which companies employ people matching a profile?
  phrasing_ops: 3
  slug: blitz-api-ai-company-search-api
- baseURL: https://agents.blitz-api.ai
  baseurl_source: declared
  description: The Enrichment API from blitz-api-ai — 10 operation(s) for enrichment.
  name: blitz-api-ai Enrichment API
  phrasing_intents:
  - id: enrichCompany
    intent: Get a full company profile from a LinkedIn URL
    question: How do I pull a complete company profile from a LinkedIn company page?
  - id: companyDistributionByCountry
    intent: Count a company's employees by country
    question: How many employees does a company have in each country?
  - id: companyDistributionByDepartment
    intent: Count a company's employees by department
    question: How are a company's employees distributed across departments?
  - id: domainToLinkedin
    intent: Find a company's LinkedIn URL from its domain
    question: How do I find the LinkedIn page for a company from its website domain?
  - id: enrichEmail
    intent: Find a verified work email from a LinkedIn profile
    question: How do I get a verified work email address from a person's LinkedIn profile?
  - id: emailToPerson
    intent: Identify a person from a verified work email
    question: How do I find a professional's full profile from their verified work email?
  - id: linkedinToDomain
    intent: Get a company's email domain from its LinkedIn URL
    question: How do I find the email domain a company uses from its LinkedIn page?
  - id: postV2EnrichmentPerson
    intent: Get a person's full profile and career history
    question: How do I get a professional's full profile and career history from their LinkedIn URL?
  phrasing_ops: 10
  slug: blitz-api-ai-enrichment-api
- baseURL: https://agents.blitz-api.ai
  baseurl_source: declared
  description: The Job Search API from blitz-api-ai — 2 operation(s) for job search.
  name: blitz-api-ai Job Search API
  phrasing_intents:
  - id: postV2JobsSearch
    intent: Search jobs across all companies
    question: How do I find open jobs matching a title and location across every company?
  - id: postV2JobsCompany
    intent: Search a company's open jobs
    question: How do I see every job a single company is hiring for?
  phrasing_ops: 2
  slug: blitz-api-ai-job-search-api
- baseURL: https://agents.blitz-api.ai
  baseurl_source: declared
  description: The Jobs API from blitz-api-ai — 2 operation(s) for jobs.
  name: blitz-api-ai Jobs API
  phrasing_intents:
  - id: postV2JobsCompany
    intent: List a company's job postings
    question: How do I get the open jobs at a single company from its LinkedIn URL?
  - id: postV2JobsSearch
    intent: Search jobs across companies
    question: Can I search open jobs by title and location across many companies?
  phrasing_ops: 2
  slug: blitz-api-ai-jobs-api
- baseURL: https://agents.blitz-api.ai
  baseurl_source: declared
  description: The People Enrichment API from blitz-api-ai — 5 operation(s) for people enrichment.
  name: blitz-api-ai People Enrichment API
  phrasing_intents:
  - id: postV2EnrichmentPerson
    intent: Get a person's full career from LinkedIn
    question: How do I get a person's full career history from their LinkedIn profile?
  - id: postV2EnrichmentEmail
    intent: Find a person's work email from LinkedIn
    question: Can I find a person's work email address from their LinkedIn profile?
  - id: postV2EnrichmentPhone
    intent: Find a person's mobile and direct phone
    question: Can I find a person's mobile and direct phone numbers from LinkedIn?
  - id: postV2EnrichmentEmail-to-person
    intent: Find a person from an email
    question: Can I get a person's profile when I only have their email address?
  - id: postV2EnrichmentPhone-to-person
    intent: Reverse lookup a person from a phone number
    question: Can I find a person from their phone number?
  phrasing_ops: 5
  slug: blitz-api-ai-people-enrichment-api
- baseURL: https://agents.blitz-api.ai
  baseurl_source: declared
  description: The People Search API from blitz-api-ai — 3 operation(s) for people search.
  name: blitz-api-ai People Search API
  phrasing_intents:
  - id: postV2SearchEmployee-finder
    intent: Find employees at a company
    question: How do I find the people who work at a company from its LinkedIn page?
  - id: postV2SearchWaterfall-icp-keyword
    intent: Find people by keyword across title tiers
    question: How do I find people at a company using keyword-based title filters?
  - id: postV2SearchPeople
    intent: Find people matching company and people criteria
    question: How do I find people who match both company and people criteria?
  phrasing_ops: 3
  slug: blitz-api-ai-people-search-api
- baseURL: https://agents.blitz-api.ai
  baseurl_source: declared
  description: The Search API from blitz-api-ai — 4 operation(s) for search.
  name: blitz-api-ai Search API
  phrasing_intents:
  - id: postV2SearchCompanies
    intent: Find companies matching ICP criteria
    question: How do I find companies in a given industry, size and location?
  - id: employeeFinder
    intent: Find employees at one company
    question: How do I find people at a company by job level and department?
  - id: postV2SearchPeople
    intent: Find decision-makers across many companies
    question: How do I find decision-makers across many companies in one search?
  - id: waterfallIcpSearch
    intent: Find the best decision-maker at a company
    question: How do I find the best decision-maker at a target company using a tiered cascade?
  phrasing_ops: 4
  slug: blitz-api-ai-search-api
- baseURL: https://agents.blitz-api.ai
  baseurl_source: declared
  description: The Utilities API from blitz-api-ai — 1 operation(s) for utilities.
  name: blitz-api-ai Utilities API
  phrasing_intents:
  - id: postV2UtilsCurrent-date
    intent: Get the current date and time
    question: What is the current date and time in a given timezone?
  phrasing_ops: 1
  slug: blitz-api-ai-utilities-api
- baseURL: https://agents.blitz-api.ai
  baseurl_source: declared
  description: The Zeroclick API from blitz-api-ai — 1 operation(s) for zeroclick.
  name: blitz-api-ai Zeroclick API
  phrasing_intents:
  - id: sellerAgentQuote
    intent: Get a free API quote and purchase guide
    question: How much would it cost to buy the API for my task?
  phrasing_ops: 1
  slug: blitz-api-ai-zeroclick-api
artifact_total: 24
common:
- group: other
  href: https://artifacts.apis.io/blitz-api-ai/capabilities/blitz-api-ai-capability-edges.yml
  title: blitz-api-ai Business Capability Map
  type: CapabilityMap
  url: capabilities/blitz-api-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/blitz-api-ai/agentic-access/blitz-api-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/blitz-api-ai-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/blitz-api-ai/rate-limits/blitz-api-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/blitz-api-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/blitz-api-ai/plans/blitz-api-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/blitz-api-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/blitz-api-ai/rules/blitz-api-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/blitz-api-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/blitz-api-ai/json-ld/blitz-api-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/blitz-api-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/blitz-api-ai/vocabulary/blitz-api-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/blitz-api-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/blitz-api-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/blitz-api-ai/data-model/blitz-api-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/blitz-api-ai-data-model.yml
- group: operate
  href: https://artifacts.apis.io/blitz-api-ai/changelog/blitz-api-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/blitz-api-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/blitz-api-ai/conventions/blitz-api-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/blitz-api-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/blitz-api-ai/authentication/blitz-api-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/blitz-api-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/blitz-api-ai/errors/blitz-api-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/blitz-api-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/blitz-api-ai/conformance/blitz-api-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/blitz-api-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/blitz-api-ai/llms/blitz-api-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/blitz-api-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/blitz-api-ai/a2a/blitz-api-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/blitz-api-ai-a2a.yml
- group: agent
  href: https://artifacts.apis.io/blitz-api-ai/well-known/blitz-api-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/blitz-api-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/blitz-api-ai/hosts/blitz-api-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/blitz-api-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/blitz-api-ai/vendors/blitz-api-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/blitz-api-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/blitz-api-ai/packages/blitz-api-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/blitz-api-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/blitz-api-ai/packages/blitz-api-ai-packages.yml
  title: ''
  type: Packages
  url: packages/blitz-api-ai-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.blitz-api.ai/legal/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://status.blitz-api.ai/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.blitz-api.ai/legal/privacy
- group: start
  title: ''
  type: Login
  url: https://app.blitz-api.ai/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://app.blitz-api.ai/changelog
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.blitz-api.ai`
- group: auth
  href: https://artifacts.apis.io/blitz-api-ai/security/blitz-api-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/blitz-api-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://blitz-api.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.blitz-api.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.blitz-api.ai/api-reference/account/get-api-key-details
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.blitz-api.ai/guide/getting-started/quickstart
- group: operate
  title: ''
  type: Support
  url: https://www.blitz-api.ai/contact
- group: commercial
  title: ''
  type: Pricing
  url: https://www.blitz-api.ai/pricing
- group: commercial
  href: https://artifacts.apis.io/blitz-api-ai/terms/blitz-api-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/blitz-api-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/blitz-api-ai/privacy/blitz-api-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/blitz-api-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/blitz-api-ai/eligibility/blitz-api-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/blitz-api-ai-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/blitz-api-ai/data-license/blitz-api-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/blitz-api-ai-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.blitz-api.ai/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.blitz-api.ai/.well-known/skills/index.json
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://agents.blitz-api.ai/openapi.json
  - status: null
    url: https://api.blitz-api.ai/openapi
  - status: null
    url: https://docs.blitz-api.ai/mcp
  - status: 401
    url: https://agents.blitz-api.ai/mcp
  - status: 401
    url: https://api.blitz-api.ai/mcp
  - status: 200
    url: https://blitz-api.ai/
  reason: partner-login
  state: gated
created: '2026-10-30'
description: BlitzAPI provides B2B data APIs enabling GTM builders to access company, people, employee, and job intelligence. Their platform offers searchable enrichment, reverse lookups, and integration via MCP server tools, with pricing starting at $99/month and a free tier of 1,000 records. The service targets developers, sales, and marketing teams seeking accurate data for decision‑making and workflow automation.
finops:
- has_sources: true
  method: derived
  name: blitz-api-ai Finops
  primary_unit: subscription
  service_category: ''
  slug: blitz-api-ai-finops
  template: false
image: https://www.blitz-api.ai/og/og-default.jpg
jsonld:
- class_count: 1
  name: Blitz Api Ai Context
  property_count: 3
  slug: blitz-api-ai-context
layout: provider
modified: '2026-10-30'
name: blitz-api-ai
nav: Providers
network: true
overview: 'blitz-api-ai publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Account API, Changelog API, Company API, and 10 more. Tagged areas include B2B, Data, Data Enrichment, and Go-To-Market.


  The blitz-api-ai catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  blitz-api-ai''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, support, pricing, and 33 more developer resources.'
plans:
- name: blitz-api-ai Plans Pricing
  plan_count: 4
  slug: blitz-api-ai-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 3
  name: blitz-api-ai Rate Limits
  slug: blitz-api-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: blitz-api-ai API Rules
  rule_count: 58
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 8
  slug: blitz-api-ai-rules
score:
  band: strong
  composite: 58.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 58.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.72
  coverage:
    artifact_dirs: 37
    catalog_earned: 69.8
    catalog_earned_first_party: 24.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 80.9
    contract_governance: 22.0
    contract_quality: 58.1
    developer_ergonomics: 57.6
    discoverability: 64.3
    operational_transparency: 57.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 58.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 38.5
      derived: 0
      marker_coverage: 0.0
      total: 13
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/blitz-api-ai/blitz-api-ai-2026-11-03T121949.png
security:
- kind: authentication
  name: blitz-api-ai Authentication
  slug: blitz-api-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: blitz-api-ai Domain Security
  slug: blitz-api-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: blitz-api-ai-company-enrichment
  slug: blitz-api-ai-company-enrichment
  url: https://artifacts.apis.io/blitz-api-ai/skills/blitz-api-ai-company-enrichment.md
- name: blitz-api-ai-company-search
  slug: blitz-api-ai-company-search
  url: https://artifacts.apis.io/blitz-api-ai/skills/blitz-api-ai-company-search.md
- name: blitz-api-ai-people-enrichment
  slug: blitz-api-ai-people-enrichment
  url: https://artifacts.apis.io/blitz-api-ai/skills/blitz-api-ai-people-enrichment.md
slug: blitz-api-ai
tags:
- B2B
- Data
- Data Enrichment
- Go-To-Market
website: https://blitz-api.ai/
---
