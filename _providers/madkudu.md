---
access_model:
  confidence: high
  label: API access add-on, contact sales
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - https://developers.madkudu.com/getting-started/usage-and-credits
  - https://developers.madkudu.com/readme.md
  - '{''url'': ''https://madkudu.com/'', ''status'': 301, ''note'': ''declared website redirects to https://hginsights.com/ — a different registrable domain (madkudu.com -> hginsights.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: templated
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 31.8
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://madapi.madkudu.com
  baseurl_source: declared
  description: The Accounts API from MadKudu — 3 operation(s) for accounts.
  name: MadKudu Accounts API
  phrasing_intents:
  - id: Accounts_getAccount
    intent: Get a company account
    question: What firmographics and customer fit score does MadKudu hold for a company?
  - id: Accounts_getAccountActivities
    intent: List a company's activities
    question: Which website visits, emails and product usage has a company had?
  - id: Accounts_getAccountTopPersons
    intent: Find a company's most engaged contacts
    question: Who are the most engaged contacts at a company?
  phrasing_ops: 3
  slug: madkudu-accounts-api
- baseURL: https://madapi.madkudu.com
  baseurl_source: declared
  description: The AI API from MadKudu — 1 operation(s) for ai.
  name: MadKudu AI API
  phrasing_intents:
  - id: AI_webSearch
    intent: Search the web with AI
    question: Can my agent search the web for me and answer the question?
  phrasing_ops: 1
  slug: madkudu-ai-api
- baseURL: https://api.madkudu.com
  baseurl_source: contract
  description: The Companies API from MadKudu — 1 operation(s) for companies.
  name: MadKudu Companies API
  phrasing_intents:
  - id: Companies_lookupCompany
    intent: Look up a company profile by domain
    question: What is the customer fit score of a company from its domain?
  - id: Companies_lookupCompanyWithPayload
    intent: Look up a company with enriched data
    question: Can I enrich a company lookup with my own data?
  phrasing_ops: 2
  slug: madkudu-companies-api
- baseURL: https://madapi.madkudu.com
  baseurl_source: declared
  description: The Enrichment API from MadKudu — 1 operation(s) for enrichment.
  name: MadKudu Enrichment API
  phrasing_intents:
  - id: Enrichment_searchJobPostings
    intent: Find a company's job postings
    question: What job openings does a company have that might signal growth?
  phrasing_ops: 1
  slug: madkudu-enrichment-api
- baseURL: https://madapi.madkudu.com
  baseurl_source: declared
  description: The Ingestion API from MadKudu — 3 operation(s) for ingestion.
  name: MadKudu Ingestion API
  phrasing_intents:
  - id: Ingestion_uploadJson
    intent: Import contact, account or activity data
    question: How do I push contact or account data into MadKudu for scoring?
  - id: Ingestion_generateUploadUrl
    intent: Generate a presigned upload URL
    question: How do I get a presigned URL to upload a file to MadKudu?
  - id: Ingestion_confirmUpload
    intent: Confirm a file upload was received
    question: How do I tell MadKudu a file upload has completed?
  phrasing_ops: 3
  slug: madkudu-ingestion-api
- baseURL: https://api.madkudu.com
  baseurl_source: contract
  description: The Job Changes API from MadKudu — 1 operation(s) for job changes.
  name: MadKudu Job Changes API
  phrasing_intents:
  - id: JobChanges_setWatchList
    intent: Set the job changes watch list
    question: How do I start tracking people for job changes?
  phrasing_ops: 1
  slug: madkudu-job-changes-api
- baseURL: https://madapi.madkudu.com
  baseurl_source: declared
  description: The Lookup API from MadKudu — 2 operation(s) for lookup.
  name: MadKudu Lookup API
  phrasing_intents:
  - id: Lookup_lookupAccounts
    intent: Find a company profile by domain or CRM ID
    question: How do I get firmographics and customer fit for a company from its website?
  - id: Lookup_lookupPersons
    intent: Find a person profile by email or CRM ID
    question: How do I get a lead score and job title for a contact from their email?
  phrasing_ops: 2
  slug: madkudu-lookup-api
- baseURL: https://madapi.madkudu.com
  baseurl_source: declared
  description: The Organisation API from MadKudu — 2 operation(s) for organisation.
  name: MadKudu Organisation API
  phrasing_intents:
  - id: Organisation_getOrganisation
    intent: Get my organization profile
    question: Which organization am I authenticated as?
  - id: Organisation_getValueProposition
    intent: Get my value proposition
    question: What value proposition does MadKudu give my organization?
  phrasing_ops: 2
  slug: madkudu-organisation-api
- baseURL: https://api.madkudu.com
  baseurl_source: contract
  description: The Persons API from MadKudu — 3 operation(s) for persons.
  name: MadKudu Persons API
  phrasing_intents:
  - id: Persons_lookupPerson
    intent: Look up a person profile by email
    question: How do I get a lead's demographic score and top signals from their email?
  - id: Persons_lookupPersonWithPayload
    intent: Score a person with an enriched payload
    question: Can I send my own enriched person data to get a customer fit score?
  - id: Persons_getPerson
    intent: Get a person profile by ID
    question: How do I get a person's job title, company and engagement score by their ID?
  - id: Persons_getPersonActivities
    intent: List a person's activities
    question: How do I see a person's email opens, website visits and meeting attendance?
  phrasing_ops: 4
  slug: madkudu-persons-api
- baseURL: https://madapi.madkudu.com
  baseurl_source: declared
  description: The Search API from MadKudu — 2 operation(s) for search.
  name: MadKudu Search API
  phrasing_intents:
  - id: Search_searchAccounts
    intent: Search company accounts
    question: How do I find companies matching a domain or industry?
  - id: Search_searchPersons
    intent: Search people
    question: How do I find people by email or title?
  phrasing_ops: 2
  slug: madkudu-search-api
- baseURL: https://madapi.madkudu.com
  baseurl_source: declared
  description: The Sourcing API from MadKudu — 3 operation(s) for sourcing.
  name: MadKudu Sourcing API
  phrasing_intents:
  - id: Sourcing_getProviders
    intent: List sourcing data providers
    question: Which data providers can I use for sourcing people?
  - id: Sourcing_discoverPersons
    intent: Discover people from data providers
    question: How do I find people from a company domain using a data provider?
  - id: Sourcing_enrichPerson
    intent: Enrich a person with email and phone
    question: How do I get a person's email and phone from a data provider?
  phrasing_ops: 3
  slug: madkudu-sourcing-api
- baseURL: https://api.madkudu.com
  baseurl_source: contract
  description: The Utilities API from MadKudu — 1 operation(s) for utilities.
  name: MadKudu Utilities API
  phrasing_intents:
  - id: Utilities_ping
    intent: Check API connectivity and authentication
    question: Is my API key working when I call the MadKudu API?
  phrasing_ops: 1
  slug: madkudu-utilities-api
artifact_total: 23
common:
- group: other
  href: https://artifacts.apis.io/madkudu/capabilities/madkudu-capability-edges.yml
  title: MadKudu Business Capability Map
  type: CapabilityMap
  url: capabilities/madkudu-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/madkudu/overlays/madkudu-madapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/madkudu-madapi-overlay.yaml
- group: other
  href: https://artifacts.apis.io/madkudu/overlays/madkudu-legacy-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/madkudu-legacy-api-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://madkudu.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.madkudu.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.madkudu.com/getting-started
- group: docs
  title: ''
  type: APIReference
  url: https://developers.madkudu.com/api
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.madkudu.com/getting-started/quickstart
- group: agent
  href: https://artifacts.apis.io/madkudu/mcp/madkudu-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/madkudu-mcp.yml
- group: build
  href: https://artifacts.apis.io/madkudu/mcp/madkudu-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/madkudu-tool-crosswalk.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/MadKudu
- group: operate
  title: ''
  type: Support
  url: mailto:support@madkudu.com
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.madkudu.com/
- group: company
  title: ''
  type: Blog
  url: https://madkudu.com/blog
- group: start
  title: ''
  type: Login
  url: https://msi.madkudu.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://hginsights.com/product/pricing-guide/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hginsights.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hginsights.com/privacy-page/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.madkudu.com
- group: auth
  href: https://artifacts.apis.io/madkudu/authentication/madkudu-authentication.yml
  title: ''
  type: Authentication
  url: authentication/madkudu-authentication.yml
- group: design
  href: https://artifacts.apis.io/madkudu/errors/madkudu-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/madkudu-problem-types.yml
- group: design
  href: https://artifacts.apis.io/madkudu/conventions/madkudu-conventions.yml
  title: ''
  type: Conventions
  url: conventions/madkudu-conventions.yml
- group: design
  href: https://artifacts.apis.io/madkudu/lifecycle/madkudu-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/madkudu-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/madkudu/data-model/madkudu-data-model.yml
  title: ''
  type: DataModel
  url: data-model/madkudu-data-model.yml
- group: start
  href: https://artifacts.apis.io/madkudu/sandbox/madkudu-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/madkudu-sandbox.yml
- group: design
  href: https://artifacts.apis.io/madkudu/conformance/madkudu-conformance.yml
  title: ''
  type: Conformance
  url: conformance/madkudu-conformance.yml
- group: auth
  href: https://artifacts.apis.io/madkudu/security/madkudu-trust-center.yml
  title: ''
  type: Compliance
  url: security/madkudu-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/madkudu/security/madkudu-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/madkudu-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/madkudu/security/madkudu-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/madkudu-domain-security.yml
- group: build
  href: https://artifacts.apis.io/madkudu/packages/madkudu-packages.yml
  title: ''
  type: Packages
  url: packages/madkudu-packages.yml
- group: build
  href: https://artifacts.apis.io/madkudu/packages/madkudu-packages.yml
  title: ''
  type: SDKs
  url: packages/madkudu-packages.yml
- group: commercial
  href: https://artifacts.apis.io/madkudu/plans/madkudu-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/madkudu-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/madkudu/rate-limits/madkudu-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/madkudu-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/madkudu/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/madkudu/llms/madkudu-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/madkudu-llms.txt
created: '2026-07-17'
description: MadKudu is a predictive lead scoring and account intelligence platform for B2B sales and marketing teams, using AI-driven propensity modeling and dynamic scoring across fit, intent, and engagement signals to surface high-propensity accounts and people. Its developer surface (MadAPI) programmatically exposes account and person lookup, enrichment, activity, search, sourcing discovery, AI web search, organisation endpoints and a "coming soon" custom ingestion API, alongside a legacy Scoring API and a hosted Model Context Protocol (MCP) server for AI agents. MadKudu publishes OpenAPI 3.1.0 for both surfaces, but only as per-operation blocks embedded in its GitBook reference — no spec document is served. MadKudu was acquired by HG Insights in 2025; the docs are now titled "HG Platform API" and API access is contact-sales. Originally backed by Partech and Techstars.
finops:
- has_sources: true
  method: derived
  name: MadKudu Finops
  primary_unit: ''
  service_category: ''
  slug: madkudu-finops
  template: true
image: https://cdn.prod.website-files.com/6107b1101d4d3e748743f234/65f31ad2b4ac6cf0cb8bd691_og-img.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.madkudu.com over HTTP; 12 tools listed.
  name: MadMCP
  slug: madmcp
modified: '2026-08-14'
name: MadKudu
nav: Providers
network: true
overview: 'MadKudu publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Accounts API, AI API, Companies API, and 9 more. Tagged areas include Company, Applicative Saas, Sales Intelligence, Lead Scoring, and Predictive Analytics.


  The MadKudu catalog on APIs.io includes 1 Spectral governance ruleset.


  MadKudu''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, authentication, and 28 more developer resources.'
plans:
- name: MadKudu Plans Pricing
  plan_count: 0
  slug: madkudu-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 2
  name: MadKudu Rate Limits
  slug: madkudu-rate-limits
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: MadKudu API Rules
  rule_count: 53
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 7
  slug: madkudu-rules
score:
  band: developing
  composite: 52.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.58
      facet: regulatory
      mean: 15.1
      score: 25.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 51.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.38
  coverage:
    artifact_dirs: 31
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 18.2
    contract_quality: 55.7
    developer_ergonomics: 69.2
    discoverability: 68.3
    operational_transparency: 38.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 52.4
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 12
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/madkudu/madkudu-2026-07-25T225833.png
security:
- kind: authentication
  name: MadKudu Authentication
  slug: madkudu-authentication
  summary_line: apiKey/http · 3 schemes
- kind: domain-security
  name: MadKudu Domain Security
  slug: madkudu-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: MadKudu Trust Center
  slug: madkudu-trust-center
  summary_line: SOC 2 Type 2, CAIQ, SIG Lite
skill_count: 3
skills:
- name: MadKudu account intelligence lookup
  slug: madkudu-account-intelligence
  url: https://artifacts.apis.io/madkudu/skills/madkudu-account-intelligence.md
- name: MadKudu hiring-signal enrichment
  slug: madkudu-hiring-signal-enrichment
  url: https://artifacts.apis.io/madkudu/skills/madkudu-hiring-signal-enrichment.md
- name: MadKudu person discovery and enrichment
  slug: madkudu-person-enrichment
  url: https://artifacts.apis.io/madkudu/skills/madkudu-person-enrichment.md
slug: madkudu
tags:
- Company
- Applicative Saas
- Sales Intelligence
- Lead Scoring
- Predictive Analytics
- Account Intelligence
- Data Enrichment
- MCP
- Agents
- Go-To-Market
website: https://madkudu.com/
---
