---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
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
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: full
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    oss_license_coverage: full
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 72.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Compabase Agentic Access
  operation_count: 45
  slug: compabase-agentic-access
  summary_line: 45 operations · 2 acting
api_count: 1
apis:
- baseURL: https://compabase.com/api/v1/
  baseurl_source: declared
  description: The Companies API from Compabase — 14 operation(s) for companies.
  name: Compabase Companies API
  phrasing_intents:
  - id: getCompanies
    intent: Search and list Polish companies
    question: How do I find companies in Poland by name, KRS or NIP?
  - id: getCompaniesCount
    intent: Count companies matching filters
    question: How many companies match my search filters?
  - id: getCompaniesKrsByKrs
    intent: Get a company's full profile by KRS
    question: What is the full profile of a company with a KRS number?
  - id: getCompaniesKrsByKrsStructurePeople
    intent: Get a company's ownership and management
    question: Who owns a company and who are its managers?
  - id: getCompaniesKrsByKrsConnections
    intent: Get a company's network connections
    question: Which companies and people are connected to a company?
  - id: getCompaniesKrsByKrsStatus
    intent: Check a company's legal status
    question: Is a company still active, in bankruptcy or liquidation?
  - id: getCompaniesKrsByKrsGroup
    intent: Get a company's corporate group
    question: Which companies are in a company's corporate group?
  - id: getCompaniesExport
    intent: Export companies in bulk
    question: Can I export a large list of companies with contact emails?
  phrasing_ops: 9
  slug: compabase-companies-api
- baseURL: https://compabase.com/api/v1/
  baseurl_source: declared
  conformant_ops: 1
  description: The Health API from Compabase — 1 operation(s) for health.
  name: Compabase Health API
  phrasing_intents:
  - id: getHealth
    intent: Check the API v1 health endpoint
    question: Is the Compabase API v1 up right now?
  phrasing_ops: 1
  slug: compabase-health-api
- baseURL: https://compabase.com/api/v1/
  baseurl_source: declared
  description: The Persons API from Compabase — 2 operation(s) for persons.
  name: Compabase Persons API
  phrasing_intents:
  - id: getPersonsSearch
    intent: Search people by name
    question: Who owns a company I'm researching?
  - id: getPersonsByPersonIdConnections
    intent: List a person's company connections
    question: Which companies is a person linked to?
  phrasing_ops: 2
  slug: compabase-persons-api
- baseURL: https://compabase.com/api/v1/
  baseurl_source: declared
  description: The Usage API from Compabase — 1 operation(s) for usage.
  name: Compabase Usage API
  phrasing_intents:
  - id: getUsage
    intent: Check monthly API quota usage
    question: How many requests has my API key used this month?
  phrasing_ops: 1
  slug: compabase-usage-api
- baseURL: https://compabase.com/api/v1/
  baseurl_source: declared
  description: The Watchlist API from Compabase — 2 operation(s) for watchlist.
  name: Compabase Watchlist API
  phrasing_intents:
  - id: getWatchlist
    intent: List companies on my watchlist
    question: Which companies am I watching on Compabase?
  - id: postWatchlistKrsByKrs
    intent: Add a KRS company to my watchlist
    question: How do I start watching a Polish company by its KRS number?
  - id: deleteWatchlistKrsByKrs
    intent: Remove a KRS company from my watchlist
    question: How do I stop watching a company I added to my watchlist?
  phrasing_ops: 3
  slug: compabase-watchlist-api
- baseURL: https://compabase.com/api/v1
  baseurl_source: declared
  description: Financial statements, original filings and financial statistics of one company.
  name: Compabase Financials API
  phrasing_intents:
  - id: getCompaniesKrsByKrsFinancialStatements
    intent: Get a company's financial metrics by KRS
    question: What revenue and EBITDA did a Polish company report in each year?
  - id: getCompaniesKrsByKrsStatistics
    intent: Get a company's peer statistics and rankings
    question: Where does a company rank against its industry peers?
  - id: getCompaniesKrsByKrsFinancialDocuments
    intent: List a company's financial documents
    question: Which financial statements are on file for a company?
  phrasing_ops: 3
  slug: compabase-financials-api
- baseURL: https://compabase.com/api/v1
  baseurl_source: declared
  description: The News API from Compabase — 2 operation(s) for news.
  name: Compabase News API
  phrasing_intents:
  - id: getCompaniesKrsByKrsNews
    intent: Read a company's news and UGC
    question: What news articles and claimed description does a company publish on its own website?
  - id: getNews
    intent: Read the latest company news feed
    question: What is the latest news from Polish companies?
  phrasing_ops: 2
  slug: compabase-news-api
- baseURL: https://compabase.com/api/v1
  baseurl_source: declared
  description: Public-register data of one company (CRBR, MSiG, KRZ, URE, BDO, SUDOP, KNF, FE, FTS, BZP/TED, NFZ contracts and waiting lists, sanctions and PEP lists, Warsaw Stock Exchange, real estate, secured liab
  name: Compabase Registers API
  phrasing_intents:
  - id: getCompaniesKrsByKrsSanctions
    intent: Screen a company for sanctions and PEPs
    question: Is this company on any sanctions or PEP lists?
  - id: getCompaniesKrsByKrsGpw
    intent: Get a company's Warsaw Stock Exchange listing
    question: Is this company listed on the Warsaw Stock Exchange?
  - id: getCompaniesKrsByKrsNfzContracts
    intent: Get a healthcare provider's NFZ contracts
    question: How much has a healthcare provider been paid by the National Health Fund each year?
  - id: getCompaniesKrsByKrsNfzQueues
    intent: Get a healthcare provider's NFZ waiting lists
    question: How long are people waiting for treatment at a hospital?
  - id: getCompaniesKrsByKrsBeneficiaries
    intent: List a company's beneficial owners
    question: Who are the beneficial owners of a company?
  - id: getCompaniesKrsByKrsCourtGazette
    intent: Get court and commercial gazette notices
    question: Has this company been called by creditors or dissolved?
  - id: getCompaniesKrsByKrsEnergyLicenses
    intent: List a company's energy concessions
    question: Which electricity, gas and heat concessions does a company hold?
  - id: getCompaniesKrsByKrsEuFunds
    intent: List a company's EU cohesion fund projects
    question: Which EU cohesion fund projects has a company received?
  phrasing_ops: 35
  slug: compabase-registers-api
- baseURL: https://compabase.com/api/v1
  baseurl_source: declared
  description: The Tenders API from Compabase — 2 operation(s) for tenders.
  name: Compabase Tenders API
  phrasing_intents:
  - id: getTenders
    intent: Search public tenders in Poland
    question: What tenders are open in a given industry in Poland?
  - id: getTendersAwards
    intent: List the largest recent contract awards
    question: Which companies won the biggest public contracts recently?
  phrasing_ops: 2
  slug: compabase-tenders-api
artifact_total: 26
asyncapis:
- description: ''
  name: Compabase Webhooks
  slug: compabase-webhooks
common:
- group: build
  href: https://artifacts.apis.io/compabase/mcp/compabase-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/compabase-tool-crosswalk.yml
- group: commercial
  href: https://artifacts.apis.io/compabase/finops/compabase-finops.yml
  title: ''
  type: FinOps
  url: finops/compabase-finops.yml
- group: design
  href: https://artifacts.apis.io/compabase/asyncapi/compabase-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/compabase-webhooks.yml
- group: operate
  href: https://artifacts.apis.io/compabase/changelog/compabase-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/compabase-changelog.yml
- group: design
  href: https://artifacts.apis.io/compabase/conventions/compabase-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/compabase-conventions.yml
- group: design
  href: https://artifacts.apis.io/compabase/conventions/compabase-conventions.yml
  title: ''
  type: Conventions
  url: conventions/compabase-conventions.yml
- group: build
  href: https://artifacts.apis.io/compabase/integrations/compabase-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/compabase-integration-edges.yml
- group: agent
  href: https://artifacts.apis.io/compabase/skills/compabase/SKILL.md
  title: ''
  type: AgentSkill
  url: skills/compabase/SKILL.md
- group: other
  title: ''
  type: APICatalog
  url: https://compabase.com/.well-known/api-catalog
- group: other
  title: ''
  type: APIsJSON
  url: https://compabase.com/apis.json
- group: other
  href: https://artifacts.apis.io/compabase/capabilities/compabase-capability-edges.yml
  title: Compabase Business Capability Map
  type: CapabilityMap
  url: capabilities/compabase-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/compabase/agentic-access/compabase-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/compabase-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/compabase/plans/compabase-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/compabase-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/compabase/rules/compabase-rules.yml
  title: ''
  type: Spectral
  url: rules/compabase-rules.yml
- group: design
  href: https://artifacts.apis.io/compabase/json-ld/compabase-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/compabase-context.jsonld
- group: design
  href: https://artifacts.apis.io/compabase/vocabulary/compabase-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/compabase-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/compabase/data-model/compabase-data-model.yml
  title: ''
  type: DataModel
  url: data-model/compabase-data-model.yml
- group: auth
  href: https://artifacts.apis.io/compabase/security/compabase-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/compabase-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/compabase/errors/compabase-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/compabase-problem-types.yml
- group: design
  href: https://artifacts.apis.io/compabase/conformance/compabase-conformance.yml
  title: ''
  type: Conformance
  url: conformance/compabase-conformance.yml
- group: agent
  href: https://artifacts.apis.io/compabase/llms/compabase-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/compabase-llms.txt
- group: agent
  href: https://artifacts.apis.io/compabase/mcp/compabase-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/compabase-mcp.yml
- group: auth
  href: https://artifacts.apis.io/compabase/well-known/compabase-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/compabase-security.txt
- group: agent
  href: https://artifacts.apis.io/compabase/well-known/compabase-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/compabase-well-known.yml
- group: other
  href: https://artifacts.apis.io/compabase/hosts/compabase-hosts.yml
  title: ''
  type: Hosts
  url: hosts/compabase-hosts.yml
- group: other
  href: https://artifacts.apis.io/compabase/vendors/compabase-vendors.yml
  title: ''
  type: Vendors
  url: vendors/compabase-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://compabase.com/status
- group: operate
  title: ''
  type: Roadmap
  url: https://compabase.com/roadmap
- group: auth
  href: https://artifacts.apis.io/compabase/authentication/compabase-authentication.yml
  title: ''
  type: Authentication
  url: authentication/compabase-authentication.yml
- group: auth
  href: https://artifacts.apis.io/compabase/security/compabase-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/compabase-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/compabase/security/compabase-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/compabase-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://compabase.com
- group: docs
  title: ''
  type: Documentation
  url: https://compabase.com/docs/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://compabase.com/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://compabase.com/docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://compabase.com/docs/
- group: operate
  title: ''
  type: Support
  url: https://compabase.com/contact?topic=sales
- group: company
  title: ''
  type: Blog
  url: https://compabase.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ContentWriterco/compabase-api
- group: commercial
  title: ''
  type: Pricing
  url: https://compabase.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://compabase.com/join
- group: commercial
  title: ''
  type: TermsOfService
  url: https://compabase.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://compabase.com/privacy
- group: commercial
  href: https://artifacts.apis.io/compabase/terms/compabase-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/compabase-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/compabase/privacy/compabase-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/compabase-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/compabase/eligibility/compabase-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/compabase-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/compabase/ai-preferences/compabase-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/compabase-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/compabase/data-license/compabase-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/compabase-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://compabase.com/.well-known/skills/index.json
created: '2026-10-08'
description: Compabase provides smart data on Polish companies, offering current financial and registry information sourced from public Polish registries. Users can verify business partners, mitigate risk, and discover trusted partners through searchable company databases filtered by revenue, location, industry, and more. The platform includes AI assistance, detailed company profiles, industry insights, and tools for due diligence, prospecting, market monitoring, and data automation.
finops:
- has_sources: true
  method: derived
  name: Compabase Finops
  primary_unit: subscription
  service_category: ''
  slug: compabase-finops
  template: false
image: https://compabase.com/og/home-en.png
json_schemas:
- name: CompanyCountResponse
  property_count: 1
  slug: compabase-company-count-response
- name: CompanyListResponse
  property_count: 2
  slug: compabase-company-list-response
- name: PersonConnectionsResponse
  property_count: 2
  slug: compabase-person-connections-response
- name: PersonSearchItem
  property_count: 4
  slug: compabase-person-search-item
- name: WatchlistAddResponse
  property_count: 4
  slug: compabase-watchlist-add-response
jsonld:
- class_count: 8
  name: Compabase Context
  property_count: 57
  slug: compabase-context
layout: provider
mcp_servers:
- description: Remote MCP server at compabase.com.
  name: Compabase MCP Server
  slug: compabase-mcp-yml
modified: '2026-12-02'
name: Compabase
nav: Providers
network: true
overview: 'Compabase publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Companies API, Health API, Persons API, and 6 more. Tagged areas include Company, Data, Polish, Business, and Finance.


  The Compabase catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Compabase''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, support, engineering blog, and 42 more developer resources.'
plans:
- name: Compabase Plans Pricing
  plan_count: 4
  slug: compabase-plans-pricing
- name: Compabase Price Estimates
  plan_count: 0
  slug: compabase-price-estimates
random_paper: 19
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Compabase API Rules
  rule_count: 60
  severity_counts:
    error: 43
    hint: 0
    info: 5
    warn: 12
  slug: compabase-rules
score:
  band: exemplar
  composite: 69.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.91
      facet: regulatory
      mean: 15.1
      score: 27.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 67.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 68.97
  coverage:
    artifact_dirs: 42
    catalog_earned: 77.8
    catalog_earned_first_party: 12.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 35.6
    contract_quality: 73.9
    developer_ergonomics: 57.6
    discoverability: 91.7
    operational_transparency: 59.5
  previous_composite: 69.0
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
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
    score: 27.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/compabase/compabase-2026-11-03T124955.png
security:
- kind: authentication
  name: Compabase Authentication
  slug: compabase-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Compabase Domain Security
  slug: compabase-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Compabase Vulnerability Disclosure
  slug: compabase-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: compabase
  slug: compabase
slug: compabase
tags:
- Company
- Data
- Polish
- Business
- Finance
- Risk Management
- Artificial Intelligence
website: https://compabase.com
---
