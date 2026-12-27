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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: HG Insights Agentic Access
  operation_count: 41
  slug: hg-insights-agentic-access
  summary_line: 41 operations · 6 acting
api_count: 1
apis:
- baseURL: https://api.hginsights.com
  baseurl_source: declared
  description: The Catalog API from HG Insights, for catalog.
  name: HG Insights Catalog API
  slug: hg-insights-catalog-api
- baseURL: https://api.hginsights.com
  baseurl_source: declared
  description: The Companies API from HG Insights, for companies.
  name: HG Insights Companies API
  slug: hg-insights-companies-api
- baseURL: https://api.hginsights.com
  baseurl_source: declared
  description: The Contacts API from HG Insights, for contacts.
  name: HG Insights Contacts API
  slug: hg-insights-contacts-api
- baseURL: https://api.hginsights.com
  baseurl_source: declared
  description: The Contracts API from HG Insights, for contracts.
  name: HG Insights Contracts API
  slug: hg-insights-contracts-api
- baseURL: https://api.hginsights.com
  baseurl_source: declared
  description: The Credits API from HG Insights, for credits.
  name: HG Insights Credits API
  slug: hg-insights-credits-api
- baseURL: https://api.hginsights.com
  baseurl_source: declared
  description: Industry taxonomy search across HG industry, NAICS 2012, and SIC 1987.
  name: HG Insights Industries API
  slug: hg-insights-industries-api
- baseURL: https://api.hginsights.com
  baseurl_source: declared
  description: The Intent API from HG Insights, for intent.
  name: HG Insights Intent API
  slug: hg-insights-intent-api
- baseURL: https://api.hginsights.com
  baseurl_source: declared
  description: Company mentions time series data.
  name: HG Insights Mentions API
  slug: hg-insights-mentions-api
- baseURL: https://api.hginsights.com
  baseurl_source: declared
  description: The Products API from HG Insights, for products.
  name: HG Insights Products API
  slug: hg-insights-products-api
- baseURL: https://api.hginsights.com
  baseurl_source: declared
  description: AI scoring models and company scores.
  name: HG Insights Scoring API
  slug: hg-insights-scoring-api
- baseURL: https://api.hginsights.com
  baseurl_source: declared
  description: Monthly intensity time series per product for a single company.
  name: HG Insights Time Series API
  slug: hg-insights-time-series-api
artifact_total: 26
common:
- group: other
  href: https://artifacts.apis.io/hg-insights/capabilities/hg-insights-capability-edges.yml
  title: HG Insights Business Capability Map
  type: CapabilityMap
  url: capabilities/hg-insights-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/hg-insights/agentic-access/hg-insights-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/hg-insights-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/hg-insights/rules/hg-insights-rules.yml
  title: ''
  type: Spectral
  url: rules/hg-insights-rules.yml
- group: design
  href: https://artifacts.apis.io/hg-insights/json-ld/hg-insights-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/hg-insights-context.jsonld
- group: design
  href: https://artifacts.apis.io/hg-insights/vocabulary/hg-insights-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/hg-insights-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/hg-insights/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/hg-insights/data-model/hg-insights-data-model.yml
  title: ''
  type: DataModel
  url: data-model/hg-insights-data-model.yml
- group: operate
  href: https://artifacts.apis.io/hg-insights/changelog/hg-insights-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/hg-insights-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.hginsights.com/
- group: auth
  href: https://artifacts.apis.io/hg-insights/authentication/hg-insights-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hg-insights-authentication.yml
- group: design
  href: https://artifacts.apis.io/hg-insights/errors/hg-insights-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/hg-insights-problem-types.yml
- group: design
  href: https://artifacts.apis.io/hg-insights/conformance/hg-insights-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hg-insights-conformance.yml
- group: agent
  href: https://artifacts.apis.io/hg-insights/llms/hg-insights-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hg-insights-llms.txt
- group: agent
  href: https://artifacts.apis.io/hg-insights/well-known/hg-insights-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hg-insights-well-known.yml
- group: other
  href: https://artifacts.apis.io/hg-insights/hosts/hg-insights-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hg-insights-hosts.yml
- group: other
  href: https://artifacts.apis.io/hg-insights/vendors/hg-insights-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hg-insights-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hginsights.com/terms-of-service/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.hginsights.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hginsights.com/privacy-page/
- group: commercial
  title: ''
  type: Pricing
  url: https://hginsights.com/product/pricing-guide/
- group: company
  title: ''
  type: Newsroom
  url: https://hginsights.com/news/
- group: operate
  title: ''
  type: ChangeLog
  url: https://data-docs.hginsights.com/v2/guides/whats-new
- group: company
  title: ''
  type: Blog
  url: https://hginsights.com/blog/
- group: start
  title: ''
  type: GettingStarted
  url: https://data-docs.hginsights.com/v2/guides/test-api-key
- group: docs
  title: ''
  type: Documentation
  url: https://help.hginsights.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.hginsights.com`
- group: docs
  title: ''
  type: APIReference
  url: https://data-docs.hginsights.com/v2/openapi.md
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/HGInsights
- group: auth
  href: https://artifacts.apis.io/hg-insights/security/hg-insights-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/hg-insights-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/hg-insights/security/hg-insights-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hg-insights-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hginsights.com/
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/hginsights/claude-consumption-analysis
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/hginsights/hgi-cli
created: '2026-12-03'
description: HG Insights provides contextual intelligence and data-driven insights for B2B technology markets. Their platform aggregates extensive technographic, firmographic, and intent data to help go‑to‑market teams identify, prioritize, and engage target accounts. HG Insights offers products such as CI Platform, Market Analyzer, Data Studio, and AI‑driven sales copilot tools, enabling modern revenue operations and strategic decision‑making across industries.
image: https://hginsights.com/wp-content/uploads/2026/10/Screenshot-2026-10-06-at-6.41.47-AM.png
json_schemas:
- name: CompaniesEnrichRequest
  property_count: 5
  slug: hg-insights-companies-enrich-request
- name: CompaniesSearchRequest
  property_count: 5
  slug: hg-insights-companies-search-request
- name: ContractSearchResponse
  property_count: 2
  slug: hg-insights-contract-search-response
- name: HierarchyRequest
  property_count: 6
  slug: hg-insights-hierarchy-request
- name: IntentEstimateResponse
  property_count: 4
  slug: hg-insights-intent-estimate-response
- name: IntentResponse
  property_count: 4
  slug: hg-insights-intent-response
jsonld:
- class_count: 120
  name: Hg Insights Context
  property_count: 235
  slug: hg-insights-context
layout: provider
modified: '2026-12-03'
name: HG Insights
nav: Providers
network: true
overview: 'HG Insights publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Catalog API, Companies API, Contacts API, and 8 more. Tagged areas include Company, B2B, Data, Intelligence, and Marketing.


  The HG Insights catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  HG Insights'' developer surface includes changelog, authentication, pricing, engineering blog, getting-started guide, documentation, API reference, and 26 more developer resources.'
random_paper: 5
rules:
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: HG Insights API Rules
  rule_count: 66
  severity_counts:
    error: 54
    hint: 0
    info: 2
    warn: 10
  slug: hg-insights-rules
score:
  band: developing
  composite: 52.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.39
      facet: regulatory
      mean: 15.1
      score: 24.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 51.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.0
  coverage:
    artifact_dirs: 26
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 22.0
    contract_quality: 78.1
    developer_ergonomics: 48.3
    discoverability: 75.0
    operational_transparency: 33.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 52.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 11
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/hg-insights/hg-insights-2026-12-08T214543.png
security:
- kind: authentication
  name: HG Insights Authentication
  slug: hg-insights-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: HG Insights Domain Security
  slug: hg-insights-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: HG Insights Trust Center
  slug: hg-insights-trust-center
  summary_line: SOC 2
skill_count: 3
skills:
- name: hg-insights-companies-search-and-enrich
  slug: hg-insights-companies-search-and-enrich
  url: https://artifacts.apis.io/hg-insights/skills/hg-insights-companies-search-and-enrich.md
- name: hg-insights-contracts-search-with-estimate
  slug: hg-insights-contracts-search-with-estimate
  url: https://artifacts.apis.io/hg-insights/skills/hg-insights-contracts-search-with-estimate.md
- name: hg-insights-intent-enrich
  slug: hg-insights-intent-enrich
  url: https://artifacts.apis.io/hg-insights/skills/hg-insights-intent-enrich.md
slug: hg-insights
tags:
- Company
- B2B
- Data
- Intelligence
- Marketing
website: https://hginsights.com/
---
