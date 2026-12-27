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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: deployed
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
    pagination_ratio: partial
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
  score: 32.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Semantic Visions s.r.o Agentic Access
  operation_count: 29
  slug: semantic-visions-s-r-o-agentic-access
  summary_line: 29 operations · 3 acting
api_count: 1
apis:
- baseURL: https://api.semantic-visions.com
  baseurl_source: declared
  description: Turn names into Semantic Visions entity IDs; every Insights search works on IDs. * **Companies** (brands, `_BR_…`) and **legal entities** (registered companies, `_CO_…`) are searched by name prefix an
  name: Semantic Visions s.r.o Insights - Entities API
  slug: semantic-visions-s-r-o-insights-entities-api
- baseURL: https://api.semantic-visions.com
  baseurl_source: declared
  description: 'A health snapshot for a list of companies in one call: the overall health score (−100 to 100) with six sub-scores, event counts, and whether the company appeared on a sanctions list. Costs 100 credits'
  name: Semantic Visions s.r.o Insights - Entities Details API
  slug: semantic-visions-s-r-o-insights-entities-details-api
- baseURL: https://api.semantic-visions.com
  baseurl_source: declared
  description: 'Reference lists used as search filters: entity types, the event taxonomy and languages. The taxonomy is a hierarchy of impact type › event category › event type and differs per entity type; `event_typ'
  name: Semantic Visions s.r.o Insights - Enumerations API
  slug: semantic-visions-s-r-o-insights-enumerations-api
- baseURL: https://api.semantic-visions.com
  baseurl_source: declared
  description: The news-based signals themselves. * **Summaries** are plain-language narratives of a real-world development over a period, with a sentiment from −2 to 2. Use them for briefings. 5 credits per summary
  name: Semantic Visions s.r.o Insights - Search API
  slug: semantic-visions-s-r-o-insights-search-api
- baseURL: https://api.semantic-visions.com
  baseurl_source: declared
  description: Start here for Watchlists. Lists the projects your account can access. Each project tracks one entity type and has a `watchlist_id`, used in every other Watchlists call, and optionally your own `clien
  name: Semantic Visions s.r.o Watchlists - Projects API
  slug: semantic-visions-s-r-o-watchlists-projects-api
- baseURL: https://api.semantic-visions.com
  baseurl_source: declared
  description: Send your entities to Semantic Visions, identified by your own `entity_id`. * **Monitoring** keeps a standing list that is checked every hour. Submitting adds or updates entities (matched on `entity_i
  name: Semantic Visions s.r.o Watchlists - Requests API
  slug: semantic-visions-s-r-o-watchlists-requests-api
- baseURL: https://api.semantic-visions.com
  baseurl_source: declared
  description: 'Download what was found for your entities. Results are **scenarios**: one entity and one event type at a point in time, with an `intensity` (1–1000) and the number of supporting articles. The articles'
  name: Semantic Visions s.r.o Watchlists - Results API
  slug: semantic-visions-s-r-o-watchlists-results-api
artifact_total: 22
common:
- group: agent
  href: https://artifacts.apis.io/semantic-visions-s-r-o/agentic-access/semantic-visions-s-r-o-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/semantic-visions-s-r-o-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/semantic-visions-s-r-o/plans/semantic-visions-s-r-o-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/semantic-visions-s-r-o-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/semantic-visions-s-r-o/rules/semantic-visions-s-r-o-rules.yml
  title: ''
  type: Spectral
  url: rules/semantic-visions-s-r-o-rules.yml
- group: design
  href: https://artifacts.apis.io/semantic-visions-s-r-o/json-ld/semantic-visions-s-r-o-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/semantic-visions-s-r-o-context.jsonld
- group: design
  href: https://artifacts.apis.io/semantic-visions-s-r-o/vocabulary/semantic-visions-s-r-o-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/semantic-visions-s-r-o-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/semantic-visions-s-r-o/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/semantic-visions-s-r-o/data-model/semantic-visions-s-r-o-data-model.yml
  title: ''
  type: DataModel
  url: data-model/semantic-visions-s-r-o-data-model.yml
- group: design
  href: https://artifacts.apis.io/semantic-visions-s-r-o/errors/semantic-visions-s-r-o-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/semantic-visions-s-r-o-problem-types.yml
- group: design
  href: https://artifacts.apis.io/semantic-visions-s-r-o/conformance/semantic-visions-s-r-o-conformance.yml
  title: ''
  type: Conformance
  url: conformance/semantic-visions-s-r-o-conformance.yml
- group: agent
  href: https://artifacts.apis.io/semantic-visions-s-r-o/llms/semantic-visions-s-r-o-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/semantic-visions-s-r-o-llms.txt
- group: agent
  href: https://artifacts.apis.io/semantic-visions-s-r-o/well-known/semantic-visions-s-r-o-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/semantic-visions-s-r-o-well-known.yml
- group: other
  href: https://artifacts.apis.io/semantic-visions-s-r-o/hosts/semantic-visions-s-r-o-hosts.yml
  title: ''
  type: Hosts
  url: hosts/semantic-visions-s-r-o-hosts.yml
- group: other
  href: https://artifacts.apis.io/semantic-visions-s-r-o/vendors/semantic-visions-s-r-o-vendors.yml
  title: ''
  type: Vendors
  url: vendors/semantic-visions-s-r-o-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.semantic-visions.com/terms-of-use
- group: operate
  title: ''
  type: StatusPage
  url: https://status.semantic-visions.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.semantic-visions.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.semantic-visions.com/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://www.semantic-visions.com/media
- group: start
  title: ''
  type: Login
  url: https://sveye.semantic-visions.com/login
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.semantic-visions.com/developers
- group: docs
  title: ''
  type: APIReference
  url: https://api.semantic-visions.com/docs
- group: auth
  href: https://artifacts.apis.io/semantic-visions-s-r-o/authentication/semantic-visions-s-r-o-authentication.yml
  title: ''
  type: Authentication
  url: authentication/semantic-visions-s-r-o-authentication.yml
- group: auth
  href: https://artifacts.apis.io/semantic-visions-s-r-o/security/semantic-visions-s-r-o-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/semantic-visions-s-r-o-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://semantic-visions.com
created: '2026-11-30'
description: Semantic Visions s.r.o is a Czech technology company specializing in advanced semantic analysis and data visualization solutions. It provides AI-driven platforms that enable businesses to extract meaningful insights from large datasets, offering services such as natural language processing, knowledge graph construction, and custom visualization dashboards. The company focuses on delivering scalable, secure, and user-friendly tools for enterprises across various sectors, including finance, healthcare, and logistics.
image: https://cdn.prod.website-files.com/67bb88ca295cefc281c913d4/69807e94f2a4882d59e9477e_sv-open-graph.jpg
json_schemas:
- name: MonitoringStatusResponse
  property_count: 9
  slug: semantic-visions-s-r-o-monitoring-status-response
- name: ProjectConfigurationResponse
  property_count: 7
  slug: semantic-visions-s-r-o-project-configuration-response
- name: ScreeningResultStatus
  property_count: 7
  slug: semantic-visions-s-r-o-screening-result-status
- name: SearchEventRequest
  property_count: 13
  slug: semantic-visions-s-r-o-search-event-request
- name: SearchSummaryRequest
  property_count: 13
  slug: semantic-visions-s-r-o-search-summary-request
- name: SummarySearchResponse
  property_count: 3
  slug: semantic-visions-s-r-o-summary-search-response
jsonld:
- class_count: 53
  name: Semantic Visions S R O Context
  property_count: 142
  slug: semantic-visions-s-r-o-context
layout: provider
modified: '2026-11-30'
name: Semantic Visions s.r.o
nav: Providers
network: true
overview: 'Semantic Visions s.r.o publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Insights - Entities API, Insights - Entities Details API, Insights - Enumerations API, and 4 more. Tagged areas include Risk Intelligence, Open Source Intelligence, Supply Chain Mapping, AML/KYC, and Market Intelligence.


  The Semantic Visions s.r.o catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Semantic Visions s.r.o''s developer surface includes pricing, API reference, authentication, and 21 more developer resources.'
plans:
- name: Semantic Visions s.r.o Plans Pricing
  plan_count: 3
  slug: semantic-visions-s-r-o-plans-pricing
random_paper: 31
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Semantic Visions s.r.o API Rules
  rule_count: 55
  severity_counts:
    error: 48
    hint: 0
    info: 2
    warn: 5
  slug: semantic-visions-s-r-o-rules
scopes:
- name: Semantic Visions s.r.o Scopes
  scope_count: 0
  slug: semantic-visions-s-r-o-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: developing
  composite: 46.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.94
      facet: regulatory
      mean: 15.1
      score: 28.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 45.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.66
  coverage:
    artifact_dirs: 22
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 60.6
    developer_ergonomics: 29.7
    discoverability: 75.0
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - czech-republic
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 46.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Semantic Visions s.r.o Authentication
  slug: semantic-visions-s-r-o-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Semantic Visions s.r.o Domain Security
  slug: semantic-visions-s-r-o-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: semantic-visions-s-r-o-insights-search-task
  slug: semantic-visions-s-r-o-insights-search-task
  url: https://artifacts.apis.io/semantic-visions-s-r-o/skills/semantic-visions-s-r-o-insights-search-task.md
- name: semantic-visions-s-r-o-monitor-watchlist
  slug: semantic-visions-s-r-o-monitor-watchlist
  url: https://artifacts.apis.io/semantic-visions-s-r-o/skills/semantic-visions-s-r-o-monitor-watchlist.md
slug: semantic-visions-s-r-o
tags:
- Risk Intelligence
- Open Source Intelligence
- Supply Chain Mapping
- AML/KYC
- Market Intelligence
- Compliance
website: https://semantic-visions.com
---
