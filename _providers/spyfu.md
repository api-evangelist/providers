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
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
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
  score: 34.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: SpyFu Agentic Access
  operation_count: 48
  slug: spyfu-agentic-access
  summary_line: 48 operations · 1 acting
api_count: 10
apis:
- baseURL: https://api.spyfu.com
  baseurl_source: declared
  description: The Account API API from SpyFu — 3 operation(s) for account api.
  name: SpyFu Account API
  phrasing_intents:
  - id: AccountApi_GetApiUsageForMonth_GET
    intent: Get monthly API usage
    question: How many API calls did my account make last month?
  - id: AccountApi_GetApiUsageForMonthByDay_GET
    intent: Get daily API usage for a month
    question: Which days in a month did I use the most API calls?
  - id: AccountApi_GetApiUsageForMonthByMethod_GET
    intent: Get monthly API usage by method
    question: Which API methods did I use most in a given month?
  phrasing_ops: 3
  slug: spyfu-account-api-api
- baseURL: https://api.spyfu.com
  baseurl_source: declared
  description: The Ad History Research API API from SpyFu — 3 operation(s) for ad history research api.
  name: SpyFu Ad History Research API
  phrasing_intents:
  - id: AdHistoryApi_GetDomainAdHistory_GET
    intent: Get historical ads for a domain
    question: What ads has a particular website been running over the years?
  - id: AdHistoryApi_GetTermAdHistory_GET
    intent: Get historical ads for a keyword
    question: Which advertisers have run ads for a given keyword?
  - id: AdHistoryApi_GetTermAdHistoryWithStats_GET
    intent: Get keyword ad history with performance stats
    question: Can I see keyword ad history along with domain performance stats?
  phrasing_ops: 3
  slug: spyfu-ad-history-research-api-api
- baseURL: https://api.spyfu.com
  baseurl_source: declared
  description: The Competitors API API from SpyFu — 3 operation(s) for competitors api.
  name: SpyFu Competitors API
  phrasing_intents:
  - id: CompetitorsApi_GetTopPpcCompetitors_GET
    intent: Find paid search competitors
    question: Which competitors are bidding on the same paid keywords as my site?
  - id: CompetitorsApi_GetTopSeoCompetitors_GET
    intent: Find organic search competitors
    question: Who ranks for the same organic keywords as my website?
  - id: CompetitorsApi_GetCombinedTopCompetitors_GET
    intent: Find combined PPC and SEO competitors
    question: Which competitors fight me in both paid ads and organic rankings?
  phrasing_ops: 3
  slug: spyfu-competitors-api-api
- baseURL: https://api.spyfu.com
  baseurl_source: declared
  description: The Domain Stats API API from SpyFu — 6 operation(s) for domain stats api.
  name: SpyFu Domain Stats API
  phrasing_intents:
  - id: DomainStatsApi_GetAllDomainStats_GET
    intent: Get a domain's full historical stats
    question: How has a domain's SEO and PPC performance trended over its whole history?
  - id: DomainStatsApi_GetLatestDomainStats_GET
    intent: Get a domain's most recent stats
    question: What is a domain's latest SEO and PPC performance right now?
  - id: DomainStatsApi_GetDomainStatsForExactDate_GET
    intent: Get a domain's stats for one month
    question: What did a domain's search rankings look like in a specific month?
  - id: DomainStatsApi_GetActiveDatesForDomain_GET
    intent: List the months a domain has stats
    question: Which months does SpyFu have stats for a given domain?
  - id: DomainStatsApi_GetBulkDomainStats_GET
    intent: Get stats for many domains at once
    question: Can I enrich a list of domains with SEO and PPC metrics in one request?
  - id: DomainStatsApi_GetMatchingDomains_GET
    intent: Find domains matching a pattern and metrics
    question: How do I find domains that contain a word like blog or car?
  phrasing_ops: 6
  slug: spyfu-domain-stats-api-api
- baseURL: https://api.spyfu.com
  baseurl_source: declared
  description: The Keyword Research API API from SpyFu — 7 operation(s) for keyword research api.
  name: SpyFu Keyword Research API
  phrasing_intents:
  - id: RelatedKeywordsV2Api_GetKeywordExpansions_GET
    intent: Expand a keyword with related terms
    question: What other keywords co-target competitors' ads for a seed term?
  - id: RelatedKeywordsV2Api_GetRelatedKeywords_GET
    intent: Find thematically related keywords
    question: What keywords share the same theme as my seed term?
  - id: RelatedKeywordsV2Api_GetQuestionKeywords_GET
    intent: Find question-based keywords
    question: What questions do people ask about a given topic?
  - id: RelatedKeywordsV2Api_GetAlsoBuysAdsForKeywords_GET
    intent: Find keywords advertisers buy alongside a seed term
    question: Which keywords do top advertisers also target in their paid campaigns?
  - id: RelatedKeywordsV2Api_GetAlsoRanksForKeywords_GET
    intent: Find keywords top-ranking sites also rank for
    question: Which keywords do the sites already ranking for my seed keyword also rank for?
  - id: RelatedKeywordsV2Api_GetTransactionKeywords_GET
    intent: Find high-intent transactional keywords
    question: Which keywords show strong buying intent for my seed topic?
  - id: RelatedKeywordsV2Api_GetKeywordsByBulkSearch_GET
    intent: Get keyword metrics for a list of exact keywords
    question: Can I pull search volume and cost estimates for a list of exact keywords at once?
  - id: RelatedKeywordsV2Api_GetKeywordsByBulkSearchPost_POST
    intent: Post a large list of keywords for bulk metrics
    question: Can I send a long list of keywords in a POST body to get bulk keyword metrics?
  phrasing_ops: 8
  slug: spyfu-keyword-research-api-api
- baseURL: https://api.spyfu.com
  baseurl_source: declared
  description: The Kombat API API from SpyFu — 2 operation(s) for kombat api.
  name: SpyFu Kombat API
  phrasing_intents:
  - id: KombatApi_GetCompetingPpcKeywords_GET
    intent: Find paid keywords shared by competitors
    question: Which paid search keywords do my competitors all rank for?
  - id: KombatApi_GetCompetingSeoKeywords_GET
    intent: Find organic keywords shared by competitors
    question: Which organic keywords are my competitors ranking for in common?
  phrasing_ops: 2
  slug: spyfu-kombat-api-api
- baseURL: https://api.spyfu.com
  baseurl_source: declared
  description: The PPC Research API API from SpyFu — 3 operation(s) for ppc research api.
  name: SpyFu PPC Research API
  phrasing_intents:
  - id: PaidSerpApi_GetMostSuccessful_GET
    intent: Get the most profitable PPC keywords for a domain
    question: Which keywords are most profitable for my domain based on search volume and competitive strength?
  - id: PaidSerpApi_GetNewKeywords_GET
    intent: Get newly acquired PPC keywords
    question: Which new paid keywords has a competitor started advertising on?
  - id: PaidSerpApi_GetPaidSerps_GET
    intent: Get the ads a domain appears in
    question: Which paid search results does a domain appear in?
  phrasing_ops: 3
  slug: spyfu-ppc-research-api-api
- baseURL: https://api.spyfu.com
  baseurl_source: declared
  description: The Ranking History API API from SpyFu — 3 operation(s) for ranking history api.
  name: SpyFu Ranking History API
  phrasing_intents:
  - id: HistoricRanking_GetHistoricRankingsForDomain_GET
    intent: Get a domain's keyword ranking history
    question: How has my domain's organic ranking trended for a set of keywords over a date range?
  - id: HistoricRanking_GetHistoricRankingsForKeywordOnDomains_GET
    intent: Compare how domains rank for one keyword
    question: Which domains rank highest for a given keyword over a date range?
  - id: HistoricRanking_GetHistoricRankingsForDomainOnKeywords_GET
    intent: Get a domain's rankings for a keyword list
    question: How has my domain's position changed for each of my target keywords?
  phrasing_ops: 3
  slug: spyfu-ranking-history-api-api
- baseURL: https://api.spyfu.com
  baseurl_source: declared
  description: The SEO Research API API from SpyFu — 17 operation(s) for seo research api.
  name: SpyFu SEO Research API
  phrasing_intents:
  - id: OrganicSerpApi_GetMostValuableKeywords_GET
    intent: List a domain's most valuable keywords
    question: Which keywords drive the most organic clicks to my site?
  - id: OrganicSerpApi_GetNewlyRankedKeywords_GET
    intent: Find keywords a domain recently ranked for
    question: Which keywords did my site start ranking for this month?
  - id: OrganicSerpApi_GetGainedRanksKeywords_GET
    intent: List keywords a domain improved on
    question: Which keywords did my site rank higher for this month?
  - id: OrganicSerpApi_GetLostRanksKeywords_GET
    intent: Find keywords a domain lost rankings on
    question: Which keywords has my site dropped out of the top 100 for?
  - id: OrganicSerpApi_GetGainedClicksKeywords_GET
    intent: Find keywords a domain gained organic clicks on
    question: Which keywords drove the biggest organic click growth for my site?
  - id: OrganicSerpApi_GetLostClicksKeywords_GET
    intent: Find keywords a domain lost organic clicks on
    question: Which keywords has my site lost organic clicks to?
  - id: OrganicSerpApi_GetJustMadeItKeywords_GET
    intent: Find keywords a site just started ranking for
    question: Which keywords did my site rank in the top 10 for this month for the first time?
  - id: OrganicSerpApi_GetJustFellOffKeywords_GET
    intent: Find keywords a site just dropped out of
    question: Which keywords did my site lose top-10 rankings for this month?
  phrasing_ops: 17
  slug: spyfu-seo-research-api-api
artifact_total: 53
collections:
- collection_type: open
  name: Account Account API API
  slug: open-spyfu-account-api-api
- collection_type: open
  name: Account Account API Ad History Research API API
  slug: open-spyfu-ad-history-research-api-api
- collection_type: open
  name: Account Account API Competitors API API
  slug: open-spyfu-competitors-api-api
- collection_type: open
  name: Account Account API Domain Stats API API
  slug: open-spyfu-domain-stats-api-api
- collection_type: open
  name: Account Account API Keyword Research API API
  slug: open-spyfu-keyword-research-api-api
- collection_type: open
  name: Account Account API Kombat API API
  slug: open-spyfu-kombat-api-api
- collection_type: open
  name: Account Account API PPC Research API API
  slug: open-spyfu-ppc-research-api-api
- collection_type: open
  name: Account Account API Ranking History API API
  slug: open-spyfu-ranking-history-api-api
- collection_type: open
  name: Account Account API SEO Research API API
  slug: open-spyfu-seo-research-api-api
common:
- group: other
  href: https://artifacts.apis.io/spyfu/capabilities/spyfu-capability-edges.yml
  title: SpyFu Business Capability Map
  type: CapabilityMap
  url: capabilities/spyfu-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/spyfu/agentic-access/spyfu-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/spyfu-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/spyfu/security/spyfu-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/spyfu-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/spyfu/authentication/spyfu-authentication.yml
  title: ''
  type: Authentication
  url: authentication/spyfu-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.spyfu.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.spyfu.com/
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/spyfu
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/spyfu
- group: other
  title: ''
  type: X
  url: https://x.com/spyfu
- group: company
  title: ''
  type: Blog
  url: https://www.spyfu.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.spyfu.com/pricing
- group: commercial
  href: https://artifacts.apis.io/spyfu/plans/spyfu-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/spyfu-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/spyfu/rate-limits/spyfu-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/spyfu-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/spyfu/finops/spyfu-finops.yml
  title: ''
  type: FinOps
  url: finops/spyfu-finops.yml
- group: agent
  href: https://artifacts.apis.io/spyfu/llms/spyfu-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/spyfu-llms.txt
- group: agent
  href: https://artifacts.apis.io/spyfu/well-known/spyfu-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/spyfu-well-known.yml
- group: agent
  href: https://artifacts.apis.io/spyfu/mcp/spyfu-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/spyfu-mcp.yml
- group: build
  href: https://artifacts.apis.io/spyfu/mcp/spyfu-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/spyfu-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/spyfu/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/spyfu/packages/spyfu-packages.yml
  title: ''
  type: Packages
  url: packages/spyfu-packages.yml
- group: design
  href: https://artifacts.apis.io/spyfu/conventions/spyfu-conventions.yml
  title: ''
  type: Conventions
  url: conventions/spyfu-conventions.yml
- group: design
  href: https://artifacts.apis.io/spyfu/errors/spyfu-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/spyfu-problem-types.yml
- group: design
  href: https://artifacts.apis.io/spyfu/lifecycle/spyfu-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/spyfu-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/spyfu/conformance/spyfu-conformance.yml
  title: ''
  type: Conformance
  url: conformance/spyfu-conformance.yml
- group: design
  href: https://artifacts.apis.io/spyfu/data-model/spyfu-data-model.yml
  title: ''
  type: DataModel
  url: data-model/spyfu-data-model.yml
- group: operate
  href: https://artifacts.apis.io/spyfu/changelog/spyfu-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/spyfu-changelog.yml
- group: design
  href: https://artifacts.apis.io/spyfu/vocabulary/spyfu-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/spyfu-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/spyfu/rules/spyfu-jsonschema-spectral-rules.yml
  title: ''
  type: Rules
  url: rules/spyfu-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/spyfu/json-ld/spyfu-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/spyfu-context.jsonld
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.spyfu.com/
- group: docs
  title: ''
  type: APIReference
  url: https://developer.spyfu.com/reference
- group: operate
  title: ''
  type: ChangeLog
  url: https://help.spyfu.com/en/articles/5640863-what-s-new-on-spyfu
- group: operate
  title: ''
  type: Support
  url: https://help.spyfu.com/en/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.spyfu.com/termsconditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.spyfu.com/privacypolicy
- group: start
  title: ''
  type: Login
  url: https://www.spyfu.com/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/spyfu
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/spyfu/spyfu_api_docs
- group: commercial
  href: https://artifacts.apis.io/spyfu/terms/spyfu-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/spyfu-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/spyfu/privacy/spyfu-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/spyfu-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/spyfu/eligibility/spyfu-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/spyfu-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/spyfu/ai-preferences/spyfu-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/spyfu-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/spyfu/data-license/spyfu-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/spyfu-data-license.yml
created: 2026-06-13
description: SpyFu is a competitive SEO and PPC intelligence platform that gives marketers and agencies programmatic access to competitor keyword rankings, ad history, backlinks, and domain performance data. The REST API covers eight research domains — Domain Stats, Ad History, PPC Research, SEO Research, Competitors, Kombat, Keyword Research, and Ranking History — and is indexed against 1.6 trillion search results, 8 billion keywords, and 152 million domains.
examples:
- key_count: 1
  name: SpyFu Ad History Examples
  slug: spyfu-ad-history-examples
- key_count: 1
  name: SpyFu Competitors Examples
  slug: spyfu-competitors-examples
- key_count: 1
  name: SpyFu Domain Stats Examples
  slug: spyfu-domain-stats-examples
- key_count: 1
  name: SpyFu Keyword Related Examples
  slug: spyfu-keyword-related-examples
- key_count: 1
  name: SpyFu Kombat Examples
  slug: spyfu-kombat-examples
- key_count: 1
  name: SpyFu Ppc Keyword Examples
  slug: spyfu-ppc-keyword-examples
- key_count: 1
  name: SpyFu Ppc Research Serp Examples
  slug: spyfu-ppc-research-serp-examples
- key_count: 1
  name: SpyFu Ranking History Examples
  slug: spyfu-ranking-history-examples
- key_count: 1
  name: SpyFu Seo Research Serp Examples
  slug: spyfu-seo-research-serp-examples
finops:
- has_sources: true
  method: searched
  name: SpyFu Finops
  primary_unit: ''
  service_category: ''
  slug: spyfu-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/spyfu.png
json_schemas:
- name: SpyFu Account API Schemas
  property_count: 0
  slug: spyfu-account
- name: SpyFu Ad History API Schemas
  property_count: 0
  slug: spyfu-ad-history
- name: SpyFu Competitors API Schemas
  property_count: 0
  slug: spyfu-competitors
- name: SpyFu Domain Stats API Schemas
  property_count: 0
  slug: spyfu-domain-stats
- name: SpyFu Keyword API Schemas
  property_count: 0
  slug: spyfu-keyword-related
- name: SpyFu Kombat API Schemas
  property_count: 0
  slug: spyfu-kombat
- name: SpyFu PPC Research API Schemas
  property_count: 0
  slug: spyfu-ppc-keyword
- name: SpyFu PPC Research API Schemas
  property_count: 0
  slug: spyfu-ppc-research-serp
- name: SpyFu Ranking History API Schemas
  property_count: 0
  slug: spyfu-ranking-history
- name: SpyFu SEO Research API Schemas
  property_count: 0
  slug: spyfu-seo-research-serp
jsonld:
- class_count: 0
  name: Spyfu Context
  property_count: 23
  slug: spyfu-context
layout: provider
mcp_servers:
- description: SpyFu serves a remote Model Context Protocol endpoint from its own developer portal host at https://developer.spyfu.com/mcp. A GET returns HTTP 200 with the plain-text body "This URL can only be acces
  name: SpyFu MCP Server
  slug: spyfu-developer-docs
modified: '2026-09-16'
name: SpyFu
nav: Providers
network: true
overview: 'SpyFu publishes 10 API contracts, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Account API, Ad History Research API, Competitors API, and 6 more. Tagged areas include SEO, PPC, Competitive Intelligence, Keyword Research, and Ad History.


  The SpyFu catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  SpyFu''s developer surface includes authentication, documentation, engineering blog, pricing, changelog, API reference, support, and 36 more developer resources.'
plans:
- name: SpyFu Plans Pricing
  plan_count: 6
  slug: spyfu-plans-pricing
- name: SpyFu Price Estimates
  plan_count: 0
  slug: spyfu-price-estimates
random_paper: 7
rate_limits:
- limit_count: 9
  name: SpyFu Rate Limits
  slug: spyfu-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: SpyFu — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: spyfu-jsonschema-spectral-rules
score:
  band: strong
  composite: 58.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 58.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.61
  coverage:
    artifact_dirs: 40
    catalog_earned: 85.2
    catalog_earned_first_party: 24.0
    catalog_gap: 29.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 28.0
    contract_quality: 65.6
    developer_ergonomics: 45.9
    discoverability: 80.0
    operational_transparency: 47.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 58.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/spyfu/spyfu-2026-06-20T194429.png
security:
- kind: authentication
  name: SpyFu Authentication
  slug: spyfu-authentication
  summary_line: apiKey/http · 3 schemes
- kind: domain-security
  name: SpyFu Domain Security
  slug: spyfu-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 6
skills:
- name: spyfu-api-usage-and-cost-control
  slug: spyfu-api-usage-and-cost-control
  url: https://artifacts.apis.io/spyfu/skills/spyfu-api-usage-and-cost-control.md
- name: spyfu-competitor-keyword-gap
  slug: spyfu-competitor-keyword-gap
  url: https://artifacts.apis.io/spyfu/skills/spyfu-competitor-keyword-gap.md
- name: spyfu-domain-competitive-audit
  slug: spyfu-domain-competitive-audit
  url: https://artifacts.apis.io/spyfu/skills/spyfu-domain-competitive-audit.md
- name: spyfu-keyword-expansion
  slug: spyfu-keyword-expansion
  url: https://artifacts.apis.io/spyfu/skills/spyfu-keyword-expansion.md
- name: spyfu-ppc-ad-intelligence
  slug: spyfu-ppc-ad-intelligence
  url: https://artifacts.apis.io/spyfu/skills/spyfu-ppc-ad-intelligence.md
- name: read-the-docs
  slug: spyfu-read-the-docs
  url: https://artifacts.apis.io/spyfu/skills/spyfu-read-the-docs.md
slug: spyfu
tags:
- SEO
- PPC
- Competitive Intelligence
- Keyword Research
- Ad History
- Backlinks
- Domain Analytics
- SERP
website: https://www.spyfu.com/
---
