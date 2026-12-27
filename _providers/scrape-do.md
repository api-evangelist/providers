---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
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
    pagination_ratio: na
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
  score: 19.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Scrape.do provides a web scraping API accessible via https://api.scrape.do/.
  name: Scrape.do API
  slug: scrapedo-api
- baseURL: https://api.scrape.do
  baseurl_source: declared
  description: Scrape.do API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-11); not the provider's own document.
  name: Scrape.do API
  slug: scrape-do-api
artifact_total: 8
common:
- group: operate
  href: https://artifacts.apis.io/scrape-do/rate-limits/scrape-do-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/scrape-do-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/scrape-do/plans/scrape-do-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/scrape-do-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/scrape-do/rules/scrape-do-rules.yml
  title: ''
  type: Spectral
  url: rules/scrape-do-rules.yml
- group: design
  href: https://artifacts.apis.io/scrape-do/json-ld/scrape-do-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/scrape-do-context.jsonld
- group: design
  href: https://artifacts.apis.io/scrape-do/vocabulary/scrape-do-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/scrape-do-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/scrape-do/data-model/scrape-do-data-model.yml
  title: ''
  type: DataModel
  url: data-model/scrape-do-data-model.yml
- group: operate
  href: https://artifacts.apis.io/scrape-do/changelog/scrape-do-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/scrape-do-changelog.yml
- group: design
  href: https://artifacts.apis.io/scrape-do/conformance/scrape-do-conformance.yml
  title: ''
  type: Conformance
  url: conformance/scrape-do-conformance.yml
- group: agent
  href: https://artifacts.apis.io/scrape-do/llms/scrape-do-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/scrape-do-llms.txt
- group: other
  href: https://artifacts.apis.io/scrape-do/hosts/scrape-do-hosts.yml
  title: ''
  type: Hosts
  url: hosts/scrape-do-hosts.yml
- group: other
  href: https://artifacts.apis.io/scrape-do/vendors/scrape-do-vendors.yml
  title: ''
  type: Vendors
  url: vendors/scrape-do-vendors.yml
- group: build
  href: https://artifacts.apis.io/scrape-do/packages/scrape-do-packages.yml
  title: ''
  type: SDKs
  url: packages/scrape-do-packages.yml
- group: build
  href: https://artifacts.apis.io/scrape-do/packages/scrape-do-packages.yml
  title: ''
  type: Packages
  url: packages/scrape-do-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://scrape.do/terms-of-use/
- group: start
  title: ''
  type: Sandbox
  url: https://dashboard.scrape.do/playground
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://scrape.do/privacy-policy/
- group: start
  title: ''
  type: Login
  url: https://dashboard.scrape.do/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/scrape-do
- group: operate
  title: ''
  type: ChangeLog
  url: https://scrape.do/documentation/changelog/
- group: company
  title: ''
  type: Blog
  url: https://scrape.do/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://scrape.do/pricing/
- group: start
  title: ''
  type: GettingStarted
  url: https://scrape.do/blog/node-unblocker
- group: auth
  href: https://artifacts.apis.io/scrape-do/security/scrape-do-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/scrape-do-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://scrape.do
- group: docs
  title: ''
  type: Documentation
  url: https://scrape.do/documentation/
coverage:
  checked: '2026-12-11'
  detail: Documentation is available at https://scrape.do/documentation/ but no OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found.
  evidence:
  - status: 200
    url: https://scrape.do/documentation/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-10'
description: Scrape.do provides a powerful toolkit for scalable web scraping, offering rotating proxies, anti‑bot bypass, headless browser rendering, and ready‑made APIs for popular services. Users can start for free with 1,000 credits, pay per‑successful request, and access features like automatic proxy rotation, geo‑targeting, and asynchronous scraping. The platform targets e‑commerce, travel, real‑estate, marketing, social media, finance, cryptocurrency, and job board data, emphasizing high success rates and expert support.
image: https://scrape.do/images/og-image.png
json_schemas:
- name: PostRequest
  property_count: 3
  slug: scrape-do-post-request
jsonld:
- class_count: 1
  name: Scrape Do Context
  property_count: 3
  slug: scrape-do-context
layout: provider
modified: '2026-12-10'
name: Scrape.do
nav: Providers
network: true
overview: 'Scrape.do is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Web Scraping, Data Extraction, and Proxies.


  The Scrape.do catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Scrape.do''s developer surface includes changelog, sandbox, engineering blog, pricing, getting-started guide, documentation, and 19 more developer resources.'
plans:
- name: Scrape.do Plans Pricing
  plan_count: 6
  slug: scrape-do-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 1
  name: Scrape.do Rate Limits
  slug: scrape-do-rate-limits
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: Scrape.do API Rules
  rule_count: 42
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 1
  slug: scrape-do-rules
score:
  band: developing
  composite: 40.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.05
      facet: regulatory
      mean: 15.1
      score: 15.4
      weight: 0.15
    base: 40.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.78
  coverage:
    artifact_dirs: 22
    catalog_earned: 68.2
    catalog_earned_first_party: 20.0
    catalog_gap: 46.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 21.2
    developer_ergonomics: 37.2
    discoverability: 64.3
    operational_transparency: 38.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 40.8
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Scrape.do Domain Security
  slug: scrape-do-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: scrape-do
tags:
- Company
- Web Scraping
- Data Extraction
- Proxies
website: https://scrape.do
---
