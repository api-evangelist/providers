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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: derived
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_server: documented
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    pagination_ratio: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 57.6
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 12
  human_in_the_loop: 0
  name: hydrafetch-com Agentic Access
  operation_count: 25
  slug: hydrafetch-com-agentic-access
  summary_line: 25 operations · 12 acting
api_count: 1
apis:
- baseURL: https://api.hydrafetch.com
  baseurl_source: declared
  description: 'Resolve a domain into the company ready to render: logos for light and dark, the palette ranked by how the site uses it, fonts, socials, and the design system behind them.'
  name: hydrafetch-com Brand API
  slug: hydrafetch-com-brand-api
- baseURL: https://api.hydrafetch.com
  baseurl_source: declared
  description: Whole sites rather than single pages. Map every URL, crawl with depth and path rules, batch a list you already have, and read the webhook deliveries for either.
  name: hydrafetch-com Crawl & batch API
  slug: hydrafetch-com-crawl-batch-api
- baseURL: https://api.hydrafetch.com
  baseurl_source: declared
  description: Pull schema-shaped JSON out of one or many pages, with optional per-field confidence and the source passage behind each value.
  name: hydrafetch-com Extract API
  slug: hydrafetch-com-extract-api
- baseURL: https://api.hydrafetch.com
  baseurl_source: declared
  description: The Feedback API from hydrafetch-com — 1 operation(s) for feedback.
  name: hydrafetch-com Feedback API
  slug: hydrafetch-com-feedback-api
- baseURL: https://api.hydrafetch.com
  baseurl_source: declared
  description: The Logo API from hydrafetch-com — 1 operation(s) for logo.
  name: hydrafetch-com Logo API
  slug: hydrafetch-com-logo-api
- baseURL: https://api.hydrafetch.com
  baseurl_source: declared
  description: Images and screenshots from a page, with source and alt text, or a rendered capture of the page as it appears.
  name: hydrafetch-com Media API
  slug: hydrafetch-com-media-api
- baseURL: https://api.hydrafetch.com
  baseurl_source: declared
  description: Turn one URL into clean, LLM-ready content. Ask for Markdown, HTML, links, or the page’s own structured data, and poll a job id when a fetch runs long.
  name: hydrafetch-com Scrape API
  slug: hydrafetch-com-scrape-api
- baseURL: https://api.hydrafetch.com
  baseurl_source: declared
  description: Search the web and get the ranked results back already scraped, so an agent has content to cite rather than links to fetch.
  name: hydrafetch-com Search API
  slug: hydrafetch-com-search-api
artifact_total: 35
common:
- group: agent
  href: https://artifacts.apis.io/hydrafetch-com/agentic-access/hydrafetch-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/hydrafetch-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/hydrafetch-com/plans/hydrafetch-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hydrafetch-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/hydrafetch-com/rules/hydrafetch-com-rules.yml
  title: ''
  type: Spectral
  url: rules/hydrafetch-com-rules.yml
- group: design
  href: https://artifacts.apis.io/hydrafetch-com/json-ld/hydrafetch-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/hydrafetch-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/hydrafetch-com/vocabulary/hydrafetch-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/hydrafetch-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/hydrafetch-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/hydrafetch-com/data-model/hydrafetch-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/hydrafetch-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/hydrafetch-com/changelog/hydrafetch-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/hydrafetch-com-changelog.yml
- group: auth
  href: https://artifacts.apis.io/hydrafetch-com/authentication/hydrafetch-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hydrafetch-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/hydrafetch-com/errors/hydrafetch-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/hydrafetch-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/hydrafetch-com/conformance/hydrafetch-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hydrafetch-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/hydrafetch-com/llms/hydrafetch-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hydrafetch-com-llms.txt
- group: other
  href: https://artifacts.apis.io/hydrafetch-com/a2a/hydrafetch-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/hydrafetch-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/hydrafetch-com/mcp/hydrafetch-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/hydrafetch-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/hydrafetch-com/well-known/hydrafetch-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hydrafetch-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/hydrafetch-com/hosts/hydrafetch-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hydrafetch-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/hydrafetch-com/vendors/hydrafetch-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hydrafetch-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hydrafetch.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hydrafetch.com/privacy/
- group: commercial
  title: ''
  type: Pricing
  url: https://hydrafetch.com/pricing/
- group: company
  title: ''
  type: Blog
  url: https://hydrafetch.com/blog/
- group: auth
  href: https://artifacts.apis.io/hydrafetch-com/security/hydrafetch-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hydrafetch-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hydrafetch.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.hydrafetch.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.hydrafetch.com/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.hydrafetch.com/quickstart
- group: operate
  title: ''
  type: Changelog
  url: https://docs.hydrafetch.com/changelog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/hydrafetch
- group: start
  title: ''
  type: SignUp
  url: https://app.hydrafetch.com/
- group: commercial
  href: https://artifacts.apis.io/hydrafetch-com/terms/hydrafetch-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/hydrafetch-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/hydrafetch-com/privacy/hydrafetch-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/hydrafetch-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/hydrafetch-com/eligibility/hydrafetch-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/hydrafetch-com-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/hydrafetch-com/data-license/hydrafetch-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/hydrafetch-com-data-license.yml
created: '2026-10-30'
description: Hydrafetch provides a web‑scraping API that converts any URL into clean Markdown and structured data for AI models. It offers endpoints for crawling, searching, extracting page content, and handling pagination, all with a simple credit‑per‑page pricing model. The service aims to simplify data acquisition for developers building LLM‑powered applications.
finops:
- has_sources: true
  method: derived
  name: hydrafetch-com Finops
  primary_unit: ''
  service_category: ''
  slug: hydrafetch-com-finops
  template: true
image: https://mintcdn.com/hydrafetch/koPVMLXM3S4OTC3p/logo/lockup-light.svg
json_schemas:
- name: BrandBatchDto
  property_count: 1
  slug: hydrafetch-com-brand-batch-dto
- name: BrandBatchResponseDto
  property_count: 1
  slug: hydrafetch-com-brand-batch-response-dto
- name: BrandLogoResponseDto
  property_count: 1
  slug: hydrafetch-com-brand-logo-response-dto
- name: BrandResponseDto
  property_count: 1
  slug: hydrafetch-com-brand-response-dto
- name: BrandSearchResponseDto
  property_count: 1
  slug: hydrafetch-com-brand-search-response-dto
- name: CrawlRequestDto
  property_count: 11
  slug: hydrafetch-com-crawl-request-dto
- name: ExtractRequestDto
  property_count: 11
  slug: hydrafetch-com-extract-request-dto
- name: MapRequestDto
  property_count: 12
  slug: hydrafetch-com-map-request-dto
- name: ResultFeedbackDto
  property_count: 5
  slug: hydrafetch-com-result-feedback-dto
- name: ResultFeedbackResponseDto
  property_count: 1
  slug: hydrafetch-com-result-feedback-response-dto
- name: ScrapeFormatRequestDto
  property_count: 18
  slug: hydrafetch-com-scrape-format-request-dto
- name: ScrapeRequestDto
  property_count: 20
  slug: hydrafetch-com-scrape-request-dto
- name: ScreenshotRequestDto
  property_count: 8
  slug: hydrafetch-com-screenshot-request-dto
- name: SearchRequestDto
  property_count: 8
  slug: hydrafetch-com-search-request-dto
- name: SearchResponseDto
  property_count: 1
  slug: hydrafetch-com-search-response-dto
- name: StyleguideResponseDto
  property_count: 1
  slug: hydrafetch-com-styleguide-response-dto
jsonld:
- class_count: 92
  name: Hydrafetch Com Context
  property_count: 237
  slug: hydrafetch-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.hydrafetch.com requiring OAuth.
  name: hydrafetch-com MCP Server
  slug: hydrafetch-com-mcp-yml
modified: '2026-10-30'
name: hydrafetch-com
nav: Providers
network: true
overview: 'hydrafetch-com publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Brand API, Crawl & batch API, Extract API, and 5 more. Tagged areas include Web Scraping, Data Extraction, Automation, and Markdown.


  The hydrafetch-com catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  hydrafetch-com''s developer surface includes changelog, authentication, pricing, engineering blog, documentation, API reference, getting-started guide, and 26 more developer resources.'
plans:
- name: hydrafetch-com Plans Pricing
  plan_count: 5
  slug: hydrafetch-com-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 0
  name: hydrafetch-com Rate Limits
  slug: hydrafetch-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 112
  extends:
  - spectral:oas
  name: hydrafetch-com API Rules
  rule_count: 71
  severity_counts:
    error: 65
    hint: 0
    info: 3
    warn: 3
  slug: hydrafetch-com-rules
scopes:
- name: hydrafetch-com Scopes
  scope_count: 0
  slug: hydrafetch-com-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: strong
  composite: 56.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.99
      facet: regulatory
      mean: 15.1
      score: 28.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 55.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.36
  coverage:
    artifact_dirs: 44
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 22.0
    contract_quality: 73.9
    developer_ergonomics: 44.6
    discoverability: 76.7
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 56.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.4
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/hydrafetch-com/hydrafetch-com-2026-11-03T133549.png
security:
- kind: authentication
  name: hydrafetch-com Authentication
  slug: hydrafetch-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: hydrafetch-com Domain Security
  slug: hydrafetch-com-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
skill_count: 1
skills:
- name: resolve-brand
  slug: hydrafetch-com-resolve-brand
slug: hydrafetch-com
tags:
- Web Scraping
- Data Extraction
- Automation
- Markdown
website: https://hydrafetch.com/
---
