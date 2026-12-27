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
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 13
  human_in_the_loop: 0
  name: The Companies API Agentic Access
  operation_count: 46
  slug: thecompaniesapi-agentic-access
  summary_line: 46 operations · 13 acting
api_count: 1
apis:
- baseURL: https://api.thecompaniesapi.com/v2
  baseurl_source: declared
  description: The actions API from The Companies API — 2 operation(s) for actions.
  name: The Companies API Actions API
  phrasing_intents:
  - id: fetchActions
    intent: List my actions
    question: Which actions have I requested?
  - id: requestAction
    intent: Request a new action
    question: How do I request a new action for a list of domains?
  - id: retryAction
    intent: Retry a failed action
    question: How do I retry an action that failed?
  phrasing_ops: 3
  slug: thecompaniesapi-actions-api
- baseURL: https://api.thecompaniesapi.com/v2
  baseurl_source: declared
  conformant_ops: 1
  description: The analytics API from The Companies API — 2 operation(s) for analytics.
  name: The Companies API Analytics API
  phrasing_intents:
  - id: fetchCompaniesAnalytics
    intent: Get analytics for a company list
    question: How do I get analytics for a company list?
  - id: exportCompaniesAnalytics
    intent: Export analytics for a company list
    question: How do I export analytics for a company list?
  phrasing_ops: 2
  slug: thecompaniesapi-analytics-api
- baseURL: https://api.thecompaniesapi.com/v2
  baseurl_source: declared
  conformant_ops: 2
  description: The companies API from The Companies API — 13 operation(s) for companies.
  name: The Companies API Companies API
  phrasing_intents:
  - id: searchCompanies
    intent: Search companies by domain or name
    question: How do I find companies matching a domain or name?
  - id: searchCompaniesPost
    intent: Search companies with a POST body
    question: Is there a POST version of the company search that takes a body?
  - id: fetchCompany
    intent: Get a company by its domain
    question: How do I look up a company's data from its website domain?
  - id: searchCompaniesByName
    intent: Search companies by company name
    question: How do I find a company when I only know its name?
  - id: searchCompaniesByPrompt
    intent: Search companies with a prompt
    question: Can I describe a company in plain language and find similar ones?
  - id: searchSimilarCompanies
    intent: Find companies similar to a domain
    question: How do I find companies that are similar to a given company's domain?
  - id: countCompanies
    intent: Count companies matching a query
    question: How many companies match a given segmentation query?
  - id: countCompaniesPost
    intent: Count companies with a POST body
    question: Is there a POST endpoint for counting companies with a body?
  phrasing_ops: 15
  slug: thecompaniesapi-companies-api
- baseURL: https://api.thecompaniesapi.com/v2
  baseurl_source: declared
  conformant_ops: 1
  description: The industries API from The Companies API — 2 operation(s) for industries.
  name: The Companies API Industries API
  phrasing_intents:
  - id: searchIndustries
    intent: Search the industry classification system
    question: What industry classifications are available for company enrichment?
  - id: searchIndustriesSimilar
    intent: Find industries similar to a given one
    question: Which industries are similar to a company's industry classification?
  phrasing_ops: 2
  slug: thecompaniesapi-industries-api
- baseURL: https://api.thecompaniesapi.com/v2
  baseurl_source: declared
  conformant_ops: 1
  description: The job-titles API from The Companies API — 1 operation(s) for job-titles.
  name: The Companies API Job Titles API
  phrasing_intents:
  - id: enrichJobTitles
    intent: Enrich a job title
    question: How do I get the standard job title for a role like software engineer?
  phrasing_ops: 1
  slug: thecompaniesapi-job-titles-api
- baseURL: https://api.thecompaniesapi.com/v2
  baseurl_source: declared
  description: The lists API from The Companies API — 5 operation(s) for lists.
  name: The Companies API Lists API
  phrasing_intents:
  - id: fetchLists
    intent: List my company lists
    question: Which company lists have I saved?
  - id: createList
    intent: Create a company list
    question: How do I save a list of companies?
  - id: updateList
    intent: Update a company list
    question: Can I change the name of a company list?
  - id: deleteList
    intent: Delete a company list
    question: How do I delete a company list?
  - id: fetchCompaniesInList
    intent: List companies in a company list
    question: What companies are in a saved company list?
  - id: fetchCompaniesInListPost
    intent: Segment companies in a list with a body query
    question: Can I segment a company list using a body query?
  - id: fetchCompanyInList
    intent: Get one company in a company list
    question: Is a specific company in a saved company list?
  - id: toggleCompaniesInList
    intent: Add or remove companies from a company list
    question: How do I add a company to a saved company list?
  phrasing_ops: 8
  slug: thecompaniesapi-lists-api
- baseURL: https://api.thecompaniesapi.com/v2
  baseurl_source: declared
  conformant_ops: 0
  description: The locations API from The Companies API — 5 operation(s) for locations.
  name: The Companies API Locations API
  phrasing_intents:
  - id: searchCities
    intent: Search cities
    question: Which cities match a name or postcode?
  - id: searchCounties
    intent: Search counties
    question: Which counties match a keyword such as UK?
  - id: searchCountries
    intent: Search countries
    question: Which countries are in the database?
  - id: searchStates
    intent: Search states
    question: Can I find states by name?
  - id: searchContinents
    intent: Search continents
    question: How do I find a continent by name?
  phrasing_ops: 5
  slug: thecompaniesapi-locations-api
- baseURL: https://api.thecompaniesapi.com/v2
  baseurl_source: declared
  description: The prompts API from The Companies API — 4 operation(s) for prompts.
  name: The Companies API Prompts API
  phrasing_intents:
  - id: fetchPrompts
    intent: List saved prompts
    question: Which saved prompts have I used?
  - id: deletePrompt
    intent: Delete a saved prompt
    question: How do I remove a prompt I saved?
  - id: productPrompt
    intent: Query a product prompt
    question: How do I ask a product prompt about a company?
  - id: promptToSegmentation
    intent: Convert a prompt into a segmentation
    question: Can I turn a prompt into a company segmentation?
  phrasing_ops: 4
  slug: thecompaniesapi-prompts-api
- baseURL: https://api.thecompaniesapi.com/v2
  baseurl_source: declared
  description: The teams API from The Companies API — 1 operation(s) for teams.
  name: The Companies API Teams API
  phrasing_intents:
  - id: fetchTeam
    intent: Get a team's information
    question: What details are stored for a team?
  - id: updateTeam
    intent: Update a team's details
    question: How do I change a team's name or website?
  phrasing_ops: 2
  slug: thecompaniesapi-teams-api
- baseURL: https://api.thecompaniesapi.com/v2
  baseurl_source: declared
  conformant_ops: 0
  description: The technologies API from The Companies API — 1 operation(s) for technologies.
  name: The Companies API Technologies API
  phrasing_intents:
  - id: searchTechnologies
    intent: Search technologies
    question: What technologies are used by a company?
  phrasing_ops: 1
  slug: thecompaniesapi-technologies-api
- baseURL: https://api.thecompaniesapi.com/v2
  baseurl_source: declared
  description: The users API from The Companies API — 1 operation(s) for users.
  name: The Companies API Users API
  phrasing_intents:
  - id: fetchUser
    intent: Get my own user profile
    question: What user profile is my API key signed in as?
  phrasing_ops: 1
  slug: thecompaniesapi-users-api
- baseURL: https://api.thecompaniesapi.com/v2
  baseurl_source: declared
  conformant_ops: 1
  description: The utilities API from The Companies API — 2 operation(s) for utilities.
  name: The Companies API Utilities API
  phrasing_intents:
  - id: fetchApiHealth
    intent: Check the API's health status
    question: Is the Companies Utilities API up and responding?
  - id: fetchOpenApi
    intent: Download the OpenAPI specification
    question: Where can I get the OpenAPI spec for the utilities API?
  phrasing_ops: 2
  slug: thecompaniesapi-utilities-api
artifact_total: 38
asyncapis:
- description: ''
  name: Thecompaniesapi Webhooks
  slug: thecompaniesapi-webhooks
collections:
- collection_type: open
  name: The Companies actions API
  slug: open-thecompaniesapi-actions-api
- collection_type: open
  name: The Companies actions analytics API
  slug: open-thecompaniesapi-analytics-api
- collection_type: open
  name: The actions companies API
  slug: open-thecompaniesapi-companies-api
- collection_type: open
  name: The Companies actions industries API
  slug: open-thecompaniesapi-industries-api
- collection_type: open
  name: The Companies actions job-titles API
  slug: open-thecompaniesapi-job-titles-api
- collection_type: open
  name: The Companies actions lists API
  slug: open-thecompaniesapi-lists-api
- collection_type: open
  name: The Companies actions locations API
  slug: open-thecompaniesapi-locations-api
- collection_type: open
  name: The Companies actions prompts API
  slug: open-thecompaniesapi-prompts-api
- collection_type: open
  name: The Companies actions teams API
  slug: open-thecompaniesapi-teams-api
- collection_type: open
  name: The Companies actions technologies API
  slug: open-thecompaniesapi-technologies-api
- collection_type: open
  name: The Companies actions users API
  slug: open-thecompaniesapi-users-api
- collection_type: open
  name: The Companies actions utilities API
  slug: open-thecompaniesapi-utilities-api
- collection_type: open
  name: The Companies API
  slug: open-thecompaniesapi
common:
- group: other
  href: https://artifacts.apis.io/thecompaniesapi/capabilities/thecompaniesapi-capability-edges.yml
  title: The Companies API Business Capability Map
  type: CapabilityMap
  url: capabilities/thecompaniesapi-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/thecompaniesapi/security/thecompaniesapi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/thecompaniesapi-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/thecompaniesapi/agentic-access/thecompaniesapi-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/thecompaniesapi-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/thecompaniesapi/authentication/thecompaniesapi-authentication.yml
  title: ''
  type: Authentication
  url: authentication/thecompaniesapi-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/thecompaniesapi
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/thecompaniesapi
- group: company
  title: ''
  type: Website
  url: https://www.thecompaniesapi.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.thecompaniesapi.com/api
- group: commercial
  href: https://artifacts.apis.io/thecompaniesapi/plans/thecompaniesapi-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/thecompaniesapi-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/thecompaniesapi/rate-limits/thecompaniesapi-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/thecompaniesapi-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/thecompaniesapi/finops/thecompaniesapi-finops.yml
  title: ''
  type: FinOps
  url: finops/thecompaniesapi-finops.yml
- group: build
  href: https://artifacts.apis.io/thecompaniesapi/packages/thecompaniesapi-packages.yml
  title: ''
  type: Packages
  url: packages/thecompaniesapi-packages.yml
- group: build
  href: https://artifacts.apis.io/thecompaniesapi/packages/thecompaniesapi-packages.yml
  title: ''
  type: SDKs
  url: packages/thecompaniesapi-packages.yml
- group: agent
  href: https://artifacts.apis.io/thecompaniesapi/llms/thecompaniesapi-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/thecompaniesapi-llms.txt
- group: design
  href: https://artifacts.apis.io/thecompaniesapi/conformance/thecompaniesapi-conformance.yml
  title: ''
  type: Conformance
  url: conformance/thecompaniesapi-conformance.yml
- group: design
  href: https://artifacts.apis.io/thecompaniesapi/errors/thecompaniesapi-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/thecompaniesapi-problem-types.yml
- group: design
  href: https://artifacts.apis.io/thecompaniesapi/lifecycle/thecompaniesapi-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/thecompaniesapi-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.thecompaniesapi.com/en/
- group: design
  href: https://artifacts.apis.io/thecompaniesapi/conventions/thecompaniesapi-conventions.yml
  title: ''
  type: Conventions
  url: conventions/thecompaniesapi-conventions.yml
- group: operate
  href: https://artifacts.apis.io/thecompaniesapi/changelog/thecompaniesapi-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/thecompaniesapi-changelog.yml
- group: design
  href: https://artifacts.apis.io/thecompaniesapi/data-model/thecompaniesapi-data-model.yml
  title: ''
  type: DataModel
  url: data-model/thecompaniesapi-data-model.yml
- group: design
  href: https://artifacts.apis.io/thecompaniesapi/asyncapi/thecompaniesapi-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/thecompaniesapi-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/thecompaniesapi/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  title: ''
  type: Roadmap
  url: https://updates.thecompaniesapi.com/roadmap
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.thecompaniesapi.com/api
- group: docs
  title: ''
  type: APIReference
  url: https://www.thecompaniesapi.com/api
- group: start
  title: ''
  type: GettingStarted
  url: https://www.thecompaniesapi.com/api
- group: operate
  title: ''
  type: Support
  url: mailto:support@thecompaniesapi.com
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.thecompaniesapi.com/product/faq
- group: commercial
  title: ''
  type: Pricing
  url: https://www.thecompaniesapi.com/pricing
- group: start
  title: ''
  type: Login
  url: https://www.thecompaniesapi.com/auth/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.thecompaniesapi.com/product/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.thecompaniesapi.com/product/privacy
- group: build
  href: https://artifacts.apis.io/thecompaniesapi/collections/thecompaniesapi.opencollection.json
  title: ''
  type: Collection
  url: collections/thecompaniesapi.opencollection.json
- group: commercial
  href: https://artifacts.apis.io/thecompaniesapi/terms/thecompaniesapi-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/thecompaniesapi-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/thecompaniesapi/privacy/thecompaniesapi-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/thecompaniesapi-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/thecompaniesapi/eligibility/thecompaniesapi-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/thecompaniesapi-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/thecompaniesapi/ai-preferences/thecompaniesapi-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/thecompaniesapi-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/thecompaniesapi/data-license/thecompaniesapi-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/thecompaniesapi-data-license.yml
created: '2026-07-11'
description: The Companies API is a company data and enrichment platform offering programmatic access to firmographic, technographic, and web-intelligence data on 50M+ companies. Its REST API (base https://api.thecompaniesapi.com, all resources under /v2) covers company search and segmentation, company enrichment by domain, email, or social profile, similar-company lookup, industry and technology reference data, location reference data, saved lists, and asynchronous bulk actions. Requests are authenticated with an API token passed in the Authorization header, billing is credit-based, and the full OpenAPI 3.1 description is published at /v2/openapi.
finops:
- has_sources: true
  method: derived
  name: The Companies API Finops
  primary_unit: credits
  service_category: ''
  slug: thecompaniesapi-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/thecompaniesapi.png
layout: provider
modified: '2026-08-14'
name: The Companies API
nav: Providers
network: true
overview: 'The Companies API publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Actions API, Analytics API, Companies API, and 9 more. Tagged areas include Company Data, Data Enrichment, Firmographics, Web Intelligence, and B2B Data.


  The The Companies API catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  The Companies API''s developer surface includes authentication, documentation, changelog, API reference, getting-started guide, support, pricing, and 32 more developer resources.'
plans:
- name: The Companies API Plans Pricing
  plan_count: 3
  slug: thecompaniesapi-plans-pricing
- name: The Companies API Price Estimates
  plan_count: 0
  slug: thecompaniesapi-price-estimates
random_paper: 34
rate_limits:
- limit_count: 5
  name: The Companies API Rate Limits
  slug: thecompaniesapi-rate-limits
rules:
- authorship: generated
  effective_rule_count: 111
  extends:
  - spectral:oas
  name: The Companies API API Rules
  rule_count: 70
  severity_counts:
    error: 62
    hint: 0
    info: 1
    warn: 7
  slug: thecompaniesapi-rules
score:
  band: exemplar
  composite: 67.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 63.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 67.44
  coverage:
    artifact_dirs: 38
    catalog_earned: 68.5
    catalog_earned_first_party: 24.0
    catalog_gap: 46.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 18.2
    contract_quality: 62.3
    developer_ergonomics: 62.2
    discoverability: 73.2
    operational_transparency: 73.8
  previous_composite: 67.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 12
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 38.9
screenshot: https://apis.io/screenshots/thecompaniesapi/thecompaniesapi-2026-08-17T080431.png
security:
- kind: authentication
  name: The Companies API Authentication
  slug: thecompaniesapi-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: The Companies API Domain Security
  slug: thecompaniesapi-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 4
skills:
- name: Build, size and page a company segment
  slug: thecompaniesapi-build-and-size-a-segment
  url: https://artifacts.apis.io/thecompaniesapi/skills/thecompaniesapi-build-and-size-a-segment.md
- name: Enrich a company from a domain, email or social profile
  slug: thecompaniesapi-enrich-company-from-identifier
  url: https://artifacts.apis.io/thecompaniesapi/skills/thecompaniesapi-enrich-company-from-identifier.md
- name: Create and maintain saved company lists
  slug: thecompaniesapi-manage-company-lists
  url: https://artifacts.apis.io/thecompaniesapi/skills/thecompaniesapi-manage-company-lists.md
- name: Run bulk work through the Actions queue
  slug: thecompaniesapi-run-bulk-work-as-actions
  url: https://artifacts.apis.io/thecompaniesapi/skills/thecompaniesapi-run-bulk-work-as-actions.md
slug: thecompaniesapi
tags:
- Company Data
- Data Enrichment
- Firmographics
- Web Intelligence
- B2B Data
- Reference Data
- Company Search
website: https://www.thecompaniesapi.com
---
