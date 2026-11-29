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
    agent_skills: derived
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: verified
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    pagination_ratio: false
    protected_resource_metadata: false
    rate_limit_signal: documented
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.5
  scored_at: '2026-11-28'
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
  slug: spyfu-account-api-api
- baseURL: https://api.spyfu.com
  baseurl_source: declared
  description: The Ad History Research API API from SpyFu — 3 operation(s) for ad history research api.
  name: SpyFu Ad History Research API
  slug: spyfu-ad-history-research-api-api
- baseURL: https://api.spyfu.com
  baseurl_source: declared
  description: The Competitors API API from SpyFu — 3 operation(s) for competitors api.
  name: SpyFu Competitors API
  slug: spyfu-competitors-api-api
- baseURL: https://api.spyfu.com
  baseurl_source: declared
  description: The Domain Stats API API from SpyFu — 6 operation(s) for domain stats api.
  name: SpyFu Domain Stats API
  slug: spyfu-domain-stats-api-api
- baseURL: https://api.spyfu.com
  baseurl_source: declared
  description: The Keyword Research API API from SpyFu — 7 operation(s) for keyword research api.
  name: SpyFu Keyword Research API
  slug: spyfu-keyword-research-api-api
- baseURL: https://api.spyfu.com
  baseurl_source: declared
  description: The Kombat API API from SpyFu — 2 operation(s) for kombat api.
  name: SpyFu Kombat API
  slug: spyfu-kombat-api-api
- baseURL: https://api.spyfu.com
  baseurl_source: declared
  description: The PPC Research API API from SpyFu — 3 operation(s) for ppc research api.
  name: SpyFu PPC Research API
  slug: spyfu-ppc-research-api-api
- baseURL: https://api.spyfu.com
  baseurl_source: declared
  description: The Ranking History API API from SpyFu — 3 operation(s) for ranking history api.
  name: SpyFu Ranking History API
  slug: spyfu-ranking-history-api-api
- baseURL: https://api.spyfu.com
  baseurl_source: declared
  description: The SEO Research API API from SpyFu — 17 operation(s) for seo research api.
  name: SpyFu SEO Research API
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
  title: ''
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
random_paper: 21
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
  composite: 58.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.53
      facet: regulatory
      mean: 15.1
      score: 18.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 58.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.49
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
    developer_ergonomics: 47.0
    discoverability: 80.0
    operational_transparency: 47.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 58.5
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
    score: 18.6
  schema_version: 0.30.0
  scored_at: '2026-11-28'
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
  summary_line: TLSv1.3 · DMARC
skill_count: 6
skills:
- name: spyfu-api-usage-and-cost-control
  slug: spyfu-api-usage-and-cost-control
- name: spyfu-competitor-keyword-gap
  slug: spyfu-competitor-keyword-gap
- name: spyfu-domain-competitive-audit
  slug: spyfu-domain-competitive-audit
- name: spyfu-keyword-expansion
  slug: spyfu-keyword-expansion
- name: spyfu-ppc-ad-intelligence
  slug: spyfu-ppc-ad-intelligence
- name: read-the-docs
  slug: spyfu-read-the-docs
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
