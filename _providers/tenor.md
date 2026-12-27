---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: na
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Tenor Agentic Access
  operation_count: 8
  slug: tenor-agentic-access
  summary_line: 8 operations
api_count: 1
apis:
- baseURL: https://tenor.googleapis.com/v2
  baseurl_source: declared
  description: The Autocomplete API from Tenor — 1 operation(s) for autocomplete.
  name: Tenor Autocomplete API
  phrasing_intents:
  - id: getAutocomplete
    intent: Suggest search terms for a partial search
    question: What autocomplete suggestions come up for a partial search term?
  phrasing_ops: 1
  slug: tenor-autocomplete-api
- baseURL: https://tenor.googleapis.com/v2
  baseurl_source: declared
  description: The Categories API from Tenor — 1 operation(s) for categories.
  name: Tenor Categories API
  phrasing_intents:
  - id: getCategories
    intent: List GIF categories
    question: What trending GIF categories are available?
  phrasing_ops: 1
  slug: tenor-categories-api
- baseURL: https://tenor.googleapis.com/v2
  baseurl_source: declared
  description: The Featured API from Tenor — 1 operation(s) for featured.
  name: Tenor Featured API
  phrasing_intents:
  - id: getFeatured
    intent: Get the current featured GIFs or stickers
    question: What GIFs are featured on Tenor right now?
  phrasing_ops: 1
  slug: tenor-featured-api
- baseURL: https://tenor.googleapis.com/v2
  baseurl_source: declared
  description: The Posts API from Tenor — 1 operation(s) for posts.
  name: Tenor Posts API
  phrasing_intents:
  - id: getPosts
    intent: Get GIFs and stickers by ID
    question: Can I fetch specific GIFs and stickers by their IDs?
  phrasing_ops: 1
  slug: tenor-posts-api
- baseURL: https://tenor.googleapis.com/v2
  baseurl_source: declared
  description: The Registershare API from Tenor — 1 operation(s) for registershare.
  name: Tenor Registershare API
  phrasing_intents:
  - id: getRegistershare
    intent: Register a GIF or sticker share
    question: How do I tell Tenor my user shared a GIF?
  phrasing_ops: 1
  slug: tenor-registershare-api
- baseURL: https://tenor.googleapis.com/v2
  baseurl_source: declared
  description: The Search API from Tenor — 1 operation(s) for search.
  name: Tenor Search API
  phrasing_intents:
  - id: getSearch
    intent: Search GIFs and stickers
    question: How do I search for GIFs by keyword?
  phrasing_ops: 1
  slug: tenor-search-api
- baseURL: https://tenor.googleapis.com/v2
  baseurl_source: declared
  description: The Search Suggestions API from Tenor — 1 operation(s) for search suggestions.
  name: Tenor Search Suggestions API
  phrasing_intents:
  - id: getSearchSuggestions
    intent: Suggest related search terms for a GIF search
    question: What related terms could a user try after searching for a GIF?
  phrasing_ops: 1
  slug: tenor-search-suggestions-api
- baseURL: https://tenor.googleapis.com/v2
  baseurl_source: declared
  description: The Trending Terms API from Tenor — 1 operation(s) for trending terms.
  name: Tenor Trending Terms API
  phrasing_intents:
  - id: getTrendingTerms
    intent: Get trending search terms
    question: What are the most trending search terms right now?
  phrasing_ops: 1
  slug: tenor-trending-terms-api
artifact_total: 40
collections:
- collection_type: open
  name: Tenor Autocomplete API
  slug: open-tenor-autocomplete-api
- collection_type: open
  name: Tenor Autocomplete Categories API
  slug: open-tenor-categories-api
- collection_type: open
  name: Tenor Autocomplete Featured API
  slug: open-tenor-featured-api
- collection_type: open
  name: Tenor Autocomplete Posts API
  slug: open-tenor-posts-api
- collection_type: open
  name: Tenor Autocomplete Registershare API
  slug: open-tenor-registershare-api
- collection_type: open
  name: Tenor Autocomplete Search API
  slug: open-tenor-search-api
- collection_type: open
  name: Tenor Autocomplete Search Suggestions API
  slug: open-tenor-search-suggestions-api
- collection_type: open
  name: Tenor Autocomplete Trending Terms API
  slug: open-tenor-trending-terms-api
common:
- group: other
  href: https://artifacts.apis.io/tenor/capabilities/tenor-capability-edges.yml
  title: Tenor Business Capability Map
  type: CapabilityMap
  url: capabilities/tenor-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/tenor/rules/tenor-rules.yml
  title: ''
  type: Spectral
  url: rules/tenor-rules.yml
- group: design
  href: https://artifacts.apis.io/tenor/rules/tenor-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/tenor-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/tenor/json-ld/tenor-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/tenor-context.jsonld
- group: design
  href: https://artifacts.apis.io/tenor/vocabulary/tenor-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tenor-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/tenor/data-model/tenor-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tenor-data-model.yml
- group: design
  href: https://artifacts.apis.io/tenor/conventions/tenor-conventions.yml
  title: ''
  type: Conventions
  url: conventions/tenor-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://g.co/vrp
- group: auth
  href: https://artifacts.apis.io/tenor/authentication/tenor-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tenor-authentication.yml
- group: operate
  href: https://artifacts.apis.io/tenor/lifecycle/tenor-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/tenor-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.cloud.google.com/
- group: design
  href: https://artifacts.apis.io/tenor/lifecycle/tenor-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/tenor-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/tenor/errors/tenor-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tenor-problem-types.yml
- group: design
  href: https://artifacts.apis.io/tenor/conformance/tenor-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tenor-conformance.yml
- group: other
  href: https://artifacts.apis.io/tenor/hosts/tenor-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tenor-hosts.yml
- group: build
  href: https://artifacts.apis.io/tenor/packages/tenor-packages.yml
  title: ''
  type: Packages
  url: packages/tenor-packages.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.google.com/tenor/guides/quickstart
- group: commercial
  href: https://artifacts.apis.io/tenor/plans/plans.yml
  title: ''
  type: Plans
  url: plans/plans.yml
- group: operate
  href: https://artifacts.apis.io/tenor/rate-limits/rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/tenor/finops/finops.yml
  title: ''
  type: FinOps
  url: finops/finops.yml
- group: company
  title: ''
  type: Website
  url: https://tenor.com/
- group: agent
  href: https://artifacts.apis.io/tenor/agentic-access/tenor-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tenor-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/tenor/security/tenor-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/tenor-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/tenor/security/tenor-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tenor-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://developers.google.com/tenor
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.google.com/tenor/guides/quickstart
- group: auth
  title: ''
  type: Authentication
  url: https://console.cloud.google.com/apis/dashboard
- group: operate
  title: ''
  type: Support
  url: https://support.google.com/tenor/answer/10455265
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tenor.com/legal-terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://policies.google.com/privacy
- group: operate
  title: ''
  type: Status
  url: https://status.cloud.google.com/
- group: commercial
  href: https://artifacts.apis.io/tenor/terms/tenor-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/tenor-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/tenor/eligibility/tenor-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/tenor-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/tenor/ai-preferences/tenor-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/tenor-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/tenor/data-license/tenor-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/tenor-data-license.yml
created: '2026-06-13'
description: 'Tenor is Google''s GIF search engine REST API that enables developers to integrate animated GIF search, trending GIFs, featured content, and category browsing into applications. The API processes over 300 million searches per day across 45+ languages with localized, region-appropriate content. Note: the developer docs state "As of Jan 2026, we are no longer accepting new API clients" and every docs page carries a Tenor API Service Discontinuation notice linking to Google''s Tenor help center.'
examples:
- key_count: 1
  name: Categories Response
  slug: categories-response
- key_count: 4
  name: Featured Request
  slug: featured-request
- key_count: 4
  name: Search Request
  slug: search-request
- key_count: 2
  name: Search Response
  slug: search-response
- key_count: 1
  name: Trending Terms Response
  slug: trending-terms-response
finops:
- has_sources: false
  method: generated
  name: Finops
  primary_unit: ''
  service_category: ''
  slug: finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/tenor.png
json_schemas:
- name: CategoryObject
  property_count: 3
  slug: CategoryObject
- name: ResponseObject
  property_count: 7
  slug: ResponseObject
- name: SearchResults
  property_count: 2
  slug: SearchResults
- name: SuggestionsResults
  property_count: 1
  slug: SuggestionsResults
- name: CategoriesResults
  property_count: 1
  slug: tenor-categories-results
- name: PostsResults
  property_count: 1
  slug: tenor-posts-results
- name: SearchResults
  property_count: 2
  slug: tenor-search-results
- name: SuggestionsResults
  property_count: 1
  slug: tenor-suggestions-results
jsonld:
- class_count: 0
  name: Tenor Api Context
  property_count: 0
  slug: tenor-api
- class_count: 6
  name: Tenor Context
  property_count: 13
  slug: tenor-context
layout: provider
modified: '2026-11-11'
name: Tenor
nav: Providers
network: true
overview: 'Tenor publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Autocomplete API, Categories API, Featured API, and 5 more. Tagged areas include GIFs, Animated Images, Search, Media, and Google.


  The Tenor catalog on APIs.io includes 2 JSON-LD contexts and 2 Spectral governance rulesets.


  Tenor''s developer surface includes authentication, documentation, getting-started guide, support, status page, and 30 more developer resources.'
plans:
- name: Plans
  plan_count: 1
  slug: plans
random_paper: 32
rate_limits:
- limit_count: 1
  name: Rate Limits
  slug: rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Tenor — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: tenor-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: Tenor API Rules
  rule_count: 47
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 1
  slug: tenor-rules
score:
  band: developing
  composite: 50.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.37
      facet: regulatory
      mean: 15.1
      score: 30.9
      weight: 0.15
    base: 47.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.32
  coverage:
    artifact_dirs: 34
    catalog_earned: 75.2
    catalog_earned_first_party: 16.0
    catalog_gap: 39.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 22.0
    contract_quality: 59.5
    developer_ergonomics: 41.9
    discoverability: 66.1
    operational_transparency: 50.0
  previous_composite: 50.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/tenor/tenor-2026-06-20T195116.png
security:
- kind: authentication
  name: Tenor Authentication
  slug: tenor-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Tenor Domain Security
  slug: tenor-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Tenor Vulnerability Disclosure
  slug: tenor-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: tenor
tags:
- GIFs
- Animated Images
- Search
- Media
- Google
website: https://tenor.com/
---
