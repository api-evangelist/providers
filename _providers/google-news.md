---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
    markdown_negotiation: true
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Google News RSS Agentic Access
  operation_count: 4
  slug: google-news-agentic-access
  summary_line: 4 operations
api_count: 1
apis:
- baseURL: https://news.google.com/rss
  baseurl_source: declared
  description: Retrieve top news headlines
  name: Google News RSS Headlines API
  slug: google-news-headlines-api
- baseURL: https://news.google.com/rss
  baseurl_source: declared
  description: Search for news articles
  name: Google News RSS Search API
  slug: google-news-search-api
- baseURL: https://news.google.com/rss
  baseurl_source: declared
  description: Retrieve news by topic
  name: Google News RSS Topics API
  slug: google-news-topics-api
artifact_total: 19
collections:
- collection_type: open
  name: Google News RSS Headlines API
  slug: open-google-news-headlines-api
- collection_type: open
  name: Google News RSS Headlines Search API
  slug: open-google-news-search-api
- collection_type: open
  name: Google News RSS Headlines Topics API
  slug: open-google-news-topics-api
- collection_type: open
  name: Google News RSS API
  slug: open-openapi
common:
- group: design
  href: https://artifacts.apis.io/google-news/conventions/google-news-conventions.yml
  title: ''
  type: Conventions
  url: conventions/google-news-conventions.yml
- group: design
  href: https://artifacts.apis.io/google-news/rules/google-news-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/google-news-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/google-news/rules/google-news-rules.yml
  title: ''
  type: Spectral
  url: rules/google-news-rules.yml
- group: design
  href: https://artifacts.apis.io/google-news/rules/google-news-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/google-news-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/google-news/json-ld/google-news-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/google-news-context.jsonld
- group: design
  href: https://artifacts.apis.io/google-news/vocabulary/google-news-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/google-news-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/google-news/data-model/google-news-data-model.yml
  title: ''
  type: DataModel
  url: data-model/google-news-data-model.yml
- group: design
  href: https://artifacts.apis.io/google-news/conformance/google-news-conformance.yml
  title: ''
  type: Conformance
  url: conformance/google-news-conformance.yml
- group: agent
  href: https://artifacts.apis.io/google-news/llms/google-news-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/google-news-llms.txt
- group: auth
  href: https://artifacts.apis.io/google-news/well-known/google-news-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/google-news-security.txt
- group: agent
  href: https://artifacts.apis.io/google-news/well-known/google-news-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/google-news-well-known.yml
- group: other
  href: https://artifacts.apis.io/google-news/hosts/google-news-hosts.yml
  title: ''
  type: Hosts
  url: hosts/google-news-hosts.yml
- group: build
  href: https://artifacts.apis.io/google-news/packages/google-news-packages.yml
  title: ''
  type: SDKs
  url: packages/google-news-packages.yml
- group: build
  href: https://artifacts.apis.io/google-news/packages/google-news-packages.yml
  title: ''
  type: Packages
  url: packages/google-news-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://accounts.google.com/ServiceLogin?hl=en-US&continue=https://myaccount.google.com/intro/security
- group: start
  title: ''
  type: Sandbox
  url: https://play.google.com/console/about/
- group: start
  title: ''
  type: Login
  url: https://accounts.google.com/v3/signin/identifier?continue=https://docs.google.com/&emr=1&followup=https://docs.google.com/&osid=1&passive=1209600&flowName=GlifWebSignIn&flowEntry=ServiceLogin&dsh=S1580488676:1794453669572446
- group: docs
  title: ''
  type: Documentation
  url: https://developers.google.com/
- group: commercial
  href: https://artifacts.apis.io/google-news/plans/google-news-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/google-news-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/google-news/rate-limits/google-news-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/google-news-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/google-news/finops/google-news-finops.yml
  title: ''
  type: FinOps
  url: finops/google-news-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.google.com/
- group: agent
  href: https://artifacts.apis.io/google-news/agentic-access/google-news-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/google-news-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/google-news/security/google-news-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/google-news-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/google-news/security/google-news-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/google-news-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/showcase/google-news-initiative
- group: start
  title: ''
  type: Portal
  url: https://news.google.com
- group: start
  title: ''
  type: GettingStarted
  url: https://news.google.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://policies.google.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://policies.google.com/privacy
- group: operate
  title: ''
  type: Support
  url: https://support.google.com/news
- group: company
  title: ''
  type: Blog
  url: https://blog.google/outreach-initiatives/google-news-initiative/rss/
- group: commercial
  href: https://artifacts.apis.io/google-news/terms/google-news-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/google-news-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/google-news/privacy/google-news-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/google-news-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/google-news/eligibility/google-news-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/google-news-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/google-news/ai-preferences/google-news-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/google-news-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/google-news/data-license/google-news-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/google-news-data-license.yml
coverage:
  checked: '2026-11-11'
  detail: Google News serves live RSS 2.0 feeds at news.google.com/rss but publishes no contract or documentation; the old /rss/help page now 302s to an /rss/unsupported feed.
  evidence:
  - status: 302
    url: https://news.google.com/rss/help
  - status: 301
    url: https://news.google.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-03-13'
description: Google News provides RSS feeds that deliver news headlines organized by topic, location, and search query. The feeds expose structured XML data that can be consumed programmatically to retrieve top stories, topic-based headlines (World, Business, Technology, Sports, etc.), location-specific news, and keyword search results across multiple languages and regions.
finops:
- has_sources: false
  method: generated
  name: Google News RSS Finops
  primary_unit: request
  service_category: API
  slug: google-news-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/google-news.png
json_schemas:
- name: Google News RSS Feed Schema
  property_count: 0
  slug: google-news
jsonld:
- class_count: 2
  name: Google News Context
  property_count: 6
  slug: google-news-context
- class_count: 0
  name: Google News Context
  property_count: 8
  slug: google-news
layout: provider
modified: '2026-05-19'
name: Google News RSS
nav: Providers
network: true
overview: 'Google News RSS publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Headlines API, Search API, and Topics API. Tagged areas include Aggregation, Google News, Headlines, Media, and News.


  The Google News RSS catalog on APIs.io includes 2 JSON-LD contexts and 3 Spectral governance rulesets.


  Google News RSS''s developer surface includes sandbox, documentation, developer portal, getting-started guide, support, engineering blog, and 31 more developer resources.'
plans:
- name: Google News RSS Plans Pricing
  plan_count: 3
  slug: google-news-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 5
  name: Google News RSS Rate Limits
  slug: google-news-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Google News RSS — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: google-news-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: Google News RSS API Rules
  rule_count: 50
  severity_counts:
    error: 48
    hint: 0
    info: 1
    warn: 1
  slug: google-news-rules
- authorship: generated
  effective_rule_count: 56
  extends:
  - spectral:oas
  name: Google News RSS API Rules
  rule_count: 15
  severity_counts:
    error: 10
    hint: 0
    info: 1
    warn: 4
  slug: google-news-spectral-rules
score:
  band: developing
  composite: 47.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.53
      facet: regulatory
      mean: 15.1
      score: 32.0
      weight: 0.15
    base: 44.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.1
  coverage:
    artifact_dirs: 31
    catalog_earned: 59.2
    catalog_earned_first_party: 0.0
    catalog_gap: 55.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 22.0
    contract_quality: 58.4
    developer_ergonomics: 34.9
    discoverability: 83.9
    operational_transparency: 16.7
  previous_composite: 47.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/google-news/google-news-2026-06-20T182219.png
security:
- kind: domain-security
  name: Google News RSS Domain Security
  slug: google-news-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Google News RSS Vulnerability Disclosure
  slug: google-news-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: google-news
tags:
- Aggregation
- Google News
- Headlines
- Media
- News
- RSS
website: https://www.google.com/
---
