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
    error_semantics: verified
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 39.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Google Custom Search Agentic Access
  operation_count: 2
  slug: google-custom-search-agentic-access
  summary_line: 2 operations
api_count: 1
apis:
- baseURL: https://customsearch.googleapis.com
  baseurl_source: declared
  description: The Custom Search Cse API from Google Custom Search — 2 operation(s) for custom search cse.
  name: Google Custom Search Custom Search Cse API
  phrasing_intents:
  - id: search.cse.list
    intent: Search the web with a Programmable Search Engine
    question: How do I search the web with my Programmable Search Engine?
  - id: search.cse.siterestrict.list
    intent: Search websites within a site restriction
    question: Can I limit a Custom Search Engine query to a single website?
  phrasing_ops: 2
  slug: google-custom-search-cse-api
artifact_total: 18
collections:
- collection_type: postman
  name: Google Custom Search JSON Customsearch API
  slug: postman-google-custom-search-customsearch-api
- collection_type: open
  name: Google Custom Search JSON Customsearch API
  slug: open-google-custom-search-customsearch-api
- collection_type: open
  name: Google Custom Search JSON API
  slug: open-openapi
common:
- group: other
  href: https://artifacts.apis.io/google-custom-search/capabilities/google-custom-search-capability-edges.yml
  title: Google Custom Search Business Capability Map
  type: CapabilityMap
  url: capabilities/google-custom-search-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/google-custom-search/rules/google-custom-search-rules.yml
  title: ''
  type: Spectral
  url: rules/google-custom-search-rules.yml
- group: design
  href: https://artifacts.apis.io/google-custom-search/rules/google-custom-search-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/google-custom-search-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/google-custom-search/json-ld/google-custom-search-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/google-custom-search-context.jsonld
- group: design
  href: https://artifacts.apis.io/google-custom-search/vocabulary/google-custom-search-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/google-custom-search-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/google-custom-search/data-model/google-custom-search-data-model.yml
  title: ''
  type: DataModel
  url: data-model/google-custom-search-data-model.yml
- group: design
  href: https://artifacts.apis.io/google-custom-search/conventions/google-custom-search-conventions.yml
  title: ''
  type: Conventions
  url: conventions/google-custom-search-conventions.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://developers.google.com/custom-search/v1/overview
- group: design
  href: https://artifacts.apis.io/google-custom-search/lifecycle/google-custom-search-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/google-custom-search-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/google-custom-search/errors/google-custom-search-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/google-custom-search-problem-types.yml
- group: design
  href: https://artifacts.apis.io/google-custom-search/conformance/google-custom-search-conformance.yml
  title: ''
  type: Conformance
  url: conformance/google-custom-search-conformance.yml
- group: agent
  href: https://artifacts.apis.io/google-custom-search/llms/google-custom-search-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/google-custom-search-llms.txt
- group: auth
  href: https://artifacts.apis.io/google-custom-search/well-known/google-custom-search-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/google-custom-search-security.txt
- group: agent
  href: https://artifacts.apis.io/google-custom-search/well-known/google-custom-search-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/google-custom-search-well-known.yml
- group: other
  href: https://artifacts.apis.io/google-custom-search/hosts/google-custom-search-hosts.yml
  title: ''
  type: Hosts
  url: hosts/google-custom-search-hosts.yml
- group: build
  href: https://artifacts.apis.io/google-custom-search/packages/google-custom-search-packages.yml
  title: ''
  type: SDKs
  url: packages/google-custom-search-packages.yml
- group: build
  href: https://artifacts.apis.io/google-custom-search/packages/google-custom-search-packages.yml
  title: ''
  type: Packages
  url: packages/google-custom-search-packages.yml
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
  url: https://accounts.google.com/v3/signin/identifier?continue=https://docs.google.com/&emr=1&followup=https://docs.google.com/&osid=1&passive=1209600&flowName=GlifWebSignIn&flowEntry=ServiceLogin&dsh=S524009570:1794451878180867
- group: commercial
  href: https://artifacts.apis.io/google-custom-search/plans/google-custom-search-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/google-custom-search-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/google-custom-search/rate-limits/google-custom-search-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/google-custom-search-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/google-custom-search/finops/google-custom-search-finops.yml
  title: ''
  type: FinOps
  url: finops/google-custom-search-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.google.com/
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/google-custom-search/overview
- group: agent
  href: https://artifacts.apis.io/google-custom-search/agentic-access/google-custom-search-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/google-custom-search-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/google-custom-search/security/google-custom-search-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/google-custom-search-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/google-custom-search/security/google-custom-search-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/google-custom-search-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/google-custom-search/authentication/google-custom-search-authentication.yml
  title: ''
  type: Authentication
  url: authentication/google-custom-search-authentication.yml
- group: start
  title: ''
  type: Portal
  url: https://developers.google.com/custom-search
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.google.com/custom-search/v1/overview
- group: docs
  title: ''
  type: Documentation
  url: https://developers.google.com/custom-search/v1/overview
- group: auth
  title: ''
  type: Authentication
  url: https://developers.google.com/custom-search/v1/introduction
- group: commercial
  title: ''
  type: Pricing
  url: https://developers.google.com/custom-search/v1/overview#pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://developers.google.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://policies.google.com/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.cloud.google.com/
- group: operate
  title: ''
  type: Support
  url: https://developers.google.com/custom-search/v1/overview#support
- group: design
  href: https://artifacts.apis.io/google-custom-search/json-ld/context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/context.jsonld
- group: commercial
  href: https://artifacts.apis.io/google-custom-search/terms/google-custom-search-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/google-custom-search-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/google-custom-search/eligibility/google-custom-search-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/google-custom-search-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/google-custom-search/data-license/google-custom-search-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/google-custom-search-data-license.yml
created: '2026-03-13'
description: The Google Custom Search JSON API allows programmatic searches over a website or collection of websites. It returns metadata about the search performed, metadata about the search engine used, and the search results including web pages and images.
finops:
- has_sources: true
  method: derived
  name: Google Custom Search Finops
  primary_unit: queries per day
  service_category: ''
  slug: google-custom-search-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/google-custom-search.png
json_schemas:
- name: Google Custom Search Result
  property_count: 14
  slug: SearchResult
- name: Search
  property_count: 8
  slug: google-custom-search-search
jsonld:
- class_count: 14
  name: context Context
  property_count: 0
  slug: context
- class_count: 4
  name: Google Custom Search Context
  property_count: 24
  slug: google-custom-search-context
layout: provider
modified: '2026-05-19'
name: Google Custom Search
nav: Providers
network: true
overview: 'Google Custom Search is listed with 1 API on the [APIs.io](https://apis.io/) network: Custom Search Cse API. Tagged areas include Custom Search, Google, Image Search, Search, and Web Search.


  The Google Custom Search catalog on APIs.io includes 2 JSON-LD contexts and 2 Spectral governance rulesets.


  Google Custom Search''s developer surface includes sandbox, authentication, developer portal, getting-started guide, documentation, pricing, support, and 35 more developer resources.'
plans:
- name: Google Custom Search Plans Pricing
  plan_count: 2
  slug: google-custom-search-plans-pricing
- name: Google Custom Search Price Estimates
  plan_count: 0
  slug: google-custom-search-price-estimates
random_paper: 24
rate_limits:
- limit_count: 2
  name: Google Custom Search Rate Limits
  slug: google-custom-search-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Google Custom Search — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: google-custom-search-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Google Custom Search API Rules
  rule_count: 56
  severity_counts:
    error: 54
    hint: 0
    info: 1
    warn: 1
  slug: google-custom-search-rules
score:
  band: strong
  composite: 66.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.53
      facet: regulatory
      mean: 15.1
      score: 32.0
      weight: 0.15
    base: 63.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 66.15
  coverage:
    artifact_dirs: 40
    catalog_earned: 78.2
    catalog_earned_first_party: 16.0
    catalog_gap: 36.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 22.0
    contract_quality: 78.1
    developer_ergonomics: 64.7
    discoverability: 83.9
    operational_transparency: 50.0
  previous_composite: 66.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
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
screenshot: https://apis.io/screenshots/google-custom-search/google-custom-search-2026-06-20T182152.png
security:
- kind: authentication
  name: Google Custom Search Authentication
  slug: google-custom-search-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Google Custom Search Domain Security
  slug: google-custom-search-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Google Custom Search Vulnerability Disclosure
  slug: google-custom-search-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: google-custom-search
tags:
- Custom Search
- Google
- Image Search
- Search
- Web Search
website: https://www.google.com/
---
