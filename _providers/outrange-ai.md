---
access_model:
  confidence: high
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
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 48.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Outrange Agentic Access
  operation_count: 9
  slug: outrange-ai-agentic-access
  summary_line: 9 operations · 4 acting
api_count: 1
apis:
- baseURL: https://api.outrange.ai/v1
  baseurl_source: declared
  description: The Crawl API from Outrange, for crawl.
  name: Outrange Crawl API
  slug: outrange-ai-crawl-api
- baseURL: https://api.outrange.ai/v1
  baseurl_source: declared
  description: The Estimate API from Outrange, for estimate.
  name: Outrange Estimate API
  slug: outrange-ai-estimate-api
- baseURL: https://api.outrange.ai/v1
  baseurl_source: declared
  description: The Map API from Outrange, for map.
  name: Outrange Map API
  slug: outrange-ai-map-api
- baseURL: https://api.outrange.ai/v1
  baseurl_source: declared
  description: The Scrape API from Outrange, for scrape.
  name: Outrange Scrape API
  slug: outrange-ai-scrape-api
- baseURL: https://api.outrange.ai/v1
  baseurl_source: declared
  description: The Search API from Outrange, for search.
  name: Outrange Search API
  slug: outrange-ai-search-api
- baseURL: https://api.outrange.ai/v1
  baseurl_source: declared
  description: The Usage API from Outrange, for usage.
  name: Outrange Usage API
  slug: outrange-ai-usage-api
artifact_total: 23
common:
- group: agent
  href: https://artifacts.apis.io/outrange-ai/agentic-access/outrange-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/outrange-ai-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/outrange-ai/rate-limits/outrange-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/outrange-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/outrange-ai/plans/outrange-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/outrange-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/outrange-ai/rules/outrange-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/outrange-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/outrange-ai/json-ld/outrange-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/outrange-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/outrange-ai/vocabulary/outrange-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/outrange-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/outrange-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/outrange-ai/data-model/outrange-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/outrange-ai-data-model.yml
- group: operate
  href: https://artifacts.apis.io/outrange-ai/changelog/outrange-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/outrange-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/outrange-ai/conventions/outrange-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/outrange-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/outrange-ai/conventions/outrange-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/outrange-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/outrange-ai/security/outrange-ai-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/outrange-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/outrange-ai/security/outrange-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/outrange-ai-vulnerability-disclosure.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://outrange.ai/docs/errors-and-limits#versioning-and-deprecation
- group: design
  href: https://artifacts.apis.io/outrange-ai/lifecycle/outrange-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/outrange-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/outrange-ai/errors/outrange-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/outrange-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/outrange-ai/conformance/outrange-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/outrange-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/outrange-ai/llms/outrange-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/outrange-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/outrange-ai/well-known/outrange-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/outrange-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/outrange-ai/hosts/outrange-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/outrange-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/outrange-ai/vendors/outrange-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/outrange-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/outrange-ai/authentication/outrange-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/outrange-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/outrange-ai/security/outrange-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/outrange-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://outrange.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://outrange.ai/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://outrange.ai/docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://outrange.ai/docs/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://outrange.ai/developers
- group: operate
  title: ''
  type: ChangeLog
  url: https://outrange.ai/changelog
- group: commercial
  title: ''
  type: Pricing
  url: https://outrange.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://outrange.ai/app/signup/
- group: start
  title: ''
  type: Login
  url: https://outrange.ai/app/keys
- group: commercial
  title: ''
  type: TermsOfService
  url: https://outrange.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://outrange.ai/privacy
- group: build
  title: ''
  type: Integrations
  url: https://outrange.ai/integrations
- group: operate
  title: ''
  type: Support
  url: mailto:support@outrange.ai
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://outrange.ai/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://outrange.ai/privacy
- group: other
  title: ''
  type: DataResidency
  url: https://outrange.ai/privacy
- group: operate
  title: ''
  type: IncidentNotification
  url: https://outrange.ai/privacy
created: '2026-12-24'
description: Outrange is a web data API for AI agents, operated by Gearby s.r.o. (Prague, Czech Republic). It searches Google by country and returns results as JSON, scrapes web pages as Markdown, text, links or JSON-LD with JavaScript rendering and browser actions, maps a site's URLs, crawls whole sites in the background, and estimates the cost of a call before it runs. Usage-based pricing in US dollars with a free monthly allowance, RFC 9457 problem-details errors, Idempotency-Key retries and a published OpenAPI 3.1 contract.
image: https://outrange.ai/assets/brand/og-image.png
json_schemas:
- name: CrawlRequest
  property_count: 9
  slug: outrange-ai-crawl-request
- name: Crawl
  property_count: 13
  slug: outrange-ai-crawl
- name: Estimate
  property_count: 9
  slug: outrange-ai-estimate
- name: ScrapeRequest
  property_count: 13
  slug: outrange-ai-scrape-request
- name: SearchRequest
  property_count: 11
  slug: outrange-ai-search-request
- name: SearchResponse
  property_count: 9
  slug: outrange-ai-search-response
jsonld:
- class_count: 22
  name: Outrange Ai Context
  property_count: 86
  slug: outrange-ai-context
layout: provider
modified: '2026-12-24'
name: Outrange
nav: Providers
network: true
overview: 'Outrange publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Crawl API, Estimate API, Map API, and 3 more. Tagged areas include Company, Web Scraping, Search, SERP, and Crawling.


  The Outrange catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Outrange''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, pricing, signup flow, and 33 more developer resources.'
plans:
- name: Outrange Plans Pricing
  plan_count: 6
  slug: outrange-ai-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 17
  name: Outrange Rate Limits
  slug: outrange-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Outrange API Rules
  rule_count: 55
  severity_counts:
    error: 50
    hint: 0
    info: 4
    warn: 1
  slug: outrange-ai-rules
score:
  band: exemplar
  composite: 67.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.59
      facet: regulatory
      mean: 15.1
      score: 45.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 63.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 67.31
  coverage:
    artifact_dirs: 26
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 78.6
    developer_ergonomics: 55.2
    discoverability: 83.9
    operational_transparency: 59.5
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 6
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 45.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Outrange Authentication
  slug: outrange-ai-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Outrange Domain Security
  slug: outrange-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Outrange Vulnerability Disclosure
  slug: outrange-ai-vulnerability-disclosure
  summary_line: contact published
skill_count: 3
skills:
- name: crawl-site
  slug: outrange-ai-crawl-site
  url: https://artifacts.apis.io/outrange-ai/skills/outrange-ai-crawl-site.md
- name: map-and-scrape
  slug: outrange-ai-map-and-scrape
  url: https://artifacts.apis.io/outrange-ai/skills/outrange-ai-map-and-scrape.md
- name: search-then-read
  slug: outrange-ai-search-then-read
  url: https://artifacts.apis.io/outrange-ai/skills/outrange-ai-search-then-read.md
slug: outrange-ai
tags:
- Company
- Web Scraping
- Search
- SERP
- Crawling
- AI Agents
- Markdown
- Data Extraction
website: https://outrange.ai/
---
