---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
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
    error_semantics: derived
    event_surface_described: false
    idempotency: na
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
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Rotten Tomatoes Agentic Access
  operation_count: 18
  slug: rottentomatoes-agentic-access
  summary_line: 18 operations
api_count: 1
apis:
- baseURL: http://api.rottentomatoes.com/api/public/v1.0
  baseurl_source: declared
  description: The Detailed Info API from Rotten Tomatoes — 6 operation(s) for detailed info.
  name: Rotten Tomatoes Detailed Info API
  slug: rottentomatoes-detailed-info-api
- baseURL: http://api.rottentomatoes.com/api/public/v1.0
  baseurl_source: declared
  description: The DVD Lists API from Rotten Tomatoes — 4 operation(s) for dvd lists.
  name: Rotten Tomatoes DVD Lists API
  slug: rottentomatoes-dvd-lists-api
- baseURL: http://api.rottentomatoes.com/api/public/v1.0
  baseurl_source: declared
  description: The Movie Lists API from Rotten Tomatoes — 4 operation(s) for movie lists.
  name: Rotten Tomatoes Movie Lists API
  slug: rottentomatoes-movie-lists-api
- baseURL: http://api.rottentomatoes.com/api/public/v1.0
  baseurl_source: declared
  description: The Search API from Rotten Tomatoes — 1 operation(s) for search.
  name: Rotten Tomatoes Search API
  slug: rottentomatoes-search-api
- baseURL: http://api.rottentomatoes.com/api/public/v1.0
  baseurl_source: declared
  description: The Top Level Lists API from Rotten Tomatoes — 3 operation(s) for top level lists.
  name: Rotten Tomatoes Top Level Lists API
  slug: rottentomatoes-top-level-lists-api
artifact_total: 27
collections:
- collection_type: open
  name: Rotten Tomatoes Detailed Info API
  slug: open-rottentomatoes-detailed-info-api
- collection_type: open
  name: Rotten Tomatoes Detailed Info DVD Lists API
  slug: open-rottentomatoes-dvd-lists-api
- collection_type: open
  name: Rotten Tomatoes Detailed Info Movie Lists API
  slug: open-rottentomatoes-movie-lists-api
- collection_type: open
  name: Rotten Tomatoes Detailed Info Search API
  slug: open-rottentomatoes-search-api
- collection_type: open
  name: Rotten Tomatoes Detailed Info Top Level Lists API
  slug: open-rottentomatoes-top-level-lists-api
common:
- group: other
  href: https://artifacts.apis.io/rottentomatoes/vendors/rottentomatoes-vendors.yml
  title: ''
  type: Vendors
  url: vendors/rottentomatoes-vendors.yml
- group: design
  href: https://artifacts.apis.io/rottentomatoes/rules/rottentomatoes-rules.yml
  title: ''
  type: Spectral
  url: rules/rottentomatoes-rules.yml
- group: design
  href: https://artifacts.apis.io/rottentomatoes/rules/rottentomatoes-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/rottentomatoes-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/rottentomatoes/vocabulary/rottentomatoes-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/rottentomatoes-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/rottentomatoes/errors/rottentomatoes-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/rottentomatoes-problem-types.yml
- group: design
  href: https://artifacts.apis.io/rottentomatoes/conformance/rottentomatoes-conformance.yml
  title: ''
  type: Conformance
  url: conformance/rottentomatoes-conformance.yml
- group: other
  href: https://artifacts.apis.io/rottentomatoes/hosts/rottentomatoes-hosts.yml
  title: ''
  type: Hosts
  url: hosts/rottentomatoes-hosts.yml
- group: build
  href: https://artifacts.apis.io/rottentomatoes/packages/rottentomatoes-packages.yml
  title: ''
  type: SDKs
  url: packages/rottentomatoes-packages.yml
- group: build
  href: https://artifacts.apis.io/rottentomatoes/packages/rottentomatoes-packages.yml
  title: ''
  type: Packages
  url: packages/rottentomatoes-packages.yml
- group: commercial
  href: https://artifacts.apis.io/rottentomatoes/plans/plans.yml
  title: ''
  type: Plans
  url: plans/plans.yml
- group: commercial
  href: https://artifacts.apis.io/rottentomatoes/finops/finops.yml
  title: ''
  type: FinOps
  url: finops/finops.yml
- group: agent
  href: https://artifacts.apis.io/rottentomatoes/agentic-access/rottentomatoes-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/rottentomatoes-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/rottentomatoes/security/rottentomatoes-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rottentomatoes-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/rottentomatoes/authentication/rottentomatoes-authentication.yml
  title: ''
  type: Authentication
  url: authentication/rottentomatoes-authentication.yml
- group: company
  title: ''
  type: Blog
  url: https://editorial.rottentomatoes.com/feed/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.fandango.com/rotten_tomatoes
- group: commercial
  title: ''
  type: TermsOfService
  url: https://developer.fandango.com/Fandango_Terms_of_Service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.versantprivacy.com/privacy
- group: other
  title: ''
  type: Licensing
  url: https://www.rottentomatoes.com/help_desk/licensing
- group: operate
  title: ''
  type: Contact
  url: https://support.fandango.com/en_us/contact/contact-us-fandango-rkksORSDO?from=RT
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/api-evangelist/rotten-tomatoes/overview
- group: commercial
  href: https://artifacts.apis.io/rottentomatoes/terms/rottentomatoes-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/rottentomatoes-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/rottentomatoes/eligibility/rottentomatoes-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/rottentomatoes-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/rottentomatoes/ai-preferences/rottentomatoes-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/rottentomatoes-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/rottentomatoes/data-license/rottentomatoes-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/rottentomatoes-data-license.yml
- group: company
  title: ''
  type: Website
  url: https://www.rottentomatoes.com
coverage:
  checked: '2026-12-12'
  detail: Developer documentation page is rendered via JavaScript and provides no machine‑readable spec.
  evidence:
  - status: unreachable
    url: https://developer.fandango.com/rotten_tomatoes
  reason: js-rendered-docs
  state: unreadable
created: '2026-06-13'
description: Rotten Tomatoes is the leading movie and TV review aggregation platform, providing Tomatometer scores, Audience Scores, critic consensus summaries, and review snippets for movies and television shows. The Rotten Tomatoes API enables approved partners to access Tomatometer and Audience scores, critic and audience reviews, box office lists, movie details, cast information, DVD release data, and search capabilities. API access is managed through the Fandango Developer Network and requires an approved application and a paid license agreement starting at $60,000 annually.
examples:
- key_count: 2
  name: Cast
  slug: cast
- key_count: 4
  name: Movie List
  slug: movie-list
- key_count: 13
  name: Movie
  slug: movie
- key_count: 4
  name: Review List
  slug: review-list
finops:
- has_sources: false
  method: generated
  name: Finops
  primary_unit: ''
  service_category: ''
  slug: finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/rottentomatoes.png
json_schemas:
- name: Cast
  property_count: 2
  slug: cast
- name: MovieList
  property_count: 4
  slug: movie-list
- name: Movie
  property_count: 13
  slug: movie
- name: Review
  property_count: 6
  slug: review
jsonld:
- class_count: 0
  name: Movie Context
  property_count: 0
  slug: movie
layout: provider
modified: '2026-06-13'
name: Rotten Tomatoes
nav: Providers
network: true
overview: 'Rotten Tomatoes publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Detailed Info API, DVD Lists API, Movie Lists API, and 2 more. Tagged areas include Movies, Television, Reviews, Ratings, and Tomatometer.


  The Rotten Tomatoes catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Rotten Tomatoes'' developer surface includes authentication, engineering blog, documentation, and 23 more developer resources.'
plans:
- name: Plans
  plan_count: 1
  slug: plans
random_paper: 24
rate_limits:
- limit_count: 0
  name: Rate Limits
  slug: rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Rotten Tomatoes — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: rottentomatoes-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: Rotten Tomatoes API Rules
  rule_count: 51
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 1
  slug: rottentomatoes-rules
score:
  band: thin
  composite: 34.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    base: 33.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.14
  coverage:
    artifact_dirs: 30
    catalog_earned: 49.8
    catalog_earned_first_party: 0.0
    catalog_gap: 65.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 22.0
    contract_quality: 46.4
    developer_ergonomics: 30.2
    discoverability: 66.1
    operational_transparency: 0.0
  previous_composite: 34.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: derived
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
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/rottentomatoes/rottentomatoes-2026-08-17T081638.png
security:
- kind: authentication
  name: Rotten Tomatoes Authentication
  slug: rottentomatoes-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Rotten Tomatoes Domain Security
  slug: rottentomatoes-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: rottentomatoes
tags:
- Movies
- Television
- Reviews
- Ratings
- Tomatometer
- Audience Score
- Entertainment
- Media
website: https://www.rottentomatoes.com
---
