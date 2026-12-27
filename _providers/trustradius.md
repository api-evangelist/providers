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
  - sandbox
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
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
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
  score: 34.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: TrustRadius Agentic Access
  operation_count: 11
  slug: trustradius-agentic-access
  summary_line: 11 operations
api_count: 1
apis:
- baseURL: https://api.trustradius.com/v1
  baseurl_source: declared
  description: Product identity and scoring. GET /product-ids exchanges a TrustRadius product slug for the opaque product `_id` and owning `vendor._id` that every other TrustRadius operation requires, and called wit
  name: TrustRadius Product Data API
  phrasing_intents:
  - id: product_ids_get
    intent: Look up product IDs by slug
    question: How do I get a product ID from its slug for other API calls?
  - id: product_scores
    intent: Get TR Score and review counts for products
    question: What is the TrustRadius score and star rating for a product?
  phrasing_ops: 2
  slug: trustradius-product-data-api
- baseURL: https://api.trustradius.com/v1
  baseurl_source: declared
  description: Downstream intent activity — which accounts are researching a vendor's products, competitor products, and software categories on TrustRadius. GET /intent returns account records with an activity strea
  name: TrustRadius Downstream Intent Data API
  phrasing_intents:
  - id: intent_data
    intent: Get intent data for researching accounts
    question: Which companies are researching a product or category on TrustRadius?
  phrasing_ops: 1
  slug: trustradius-intent-data-api
- baseURL: https://api.trustradius.com/v1
  baseurl_source: declared
  description: 'Licensed review-quote syndication. GET /trustquotes returns review excerpts with the quote text, a link and rating for the source review, reviewer identity and firmographics, an isAnonymous flag, and '
  name: TrustRadius TrustQuotes Content Syndication API
  phrasing_intents:
  - id: tqw_pages_get
    intent: Get TrustQuotes for web performance
    question: How do I get TrustQuotes for web performance?
  - id: trustquotes_get
    intent: Get TrustQuotes with tags
    question: How do I get TrustQuotes that have a certain tag?
  - id: tags_get
    intent: Get tags used for TrustQuotes
    question: How do I find the Tag Group ID by its name?
  phrasing_ops: 3
  slug: trustradius-trustquotes-api
- baseURL: https://api.trustradius.com/v1
  baseurl_source: declared
  description: Profile traffic reporting. GET /reports/traffic/products returns page views, visits and visitors per product per day alongside the matching category-level totals, so share-of-category is computable cl
  name: TrustRadius Traffic Data API
  phrasing_intents:
  - id: get_traffic_page_types
    intent: Get page-level traffic for products
    question: How many page views did each page of a product get?
  - id: get_traffic_products
    intent: Get aggregate traffic for products
    question: What is the total page views and visits for a product?
  phrasing_ops: 2
  slug: trustradius-traffic-data-api
- baseURL: https://api.trustradius.com/v1
  baseurl_source: declared
  description: Identified-company reporting, tagged `Legacy` by TrustRadius in its own specification. GET /reports/visitor-insights/companies returns firmographics (name, SIC code, size, location, web and social han
  name: TrustRadius Legacy Visitor Insights API
  phrasing_intents:
  - id: visitor_insights_report
    intent: Get aggregate visit counts for researching companies
    question: How many companies researching a product on TrustRadius have a given number of employees?
  - id: visitor_insights_report_pages_get
    intent: Get page view detail for researching companies
    question: Which pages did researching companies view while comparing products?
  - id: account_details
    intent: Get visitor activity for a company account
    question: Which companies are researching my product on TrustRadius and how many visitors did they send?
  phrasing_ops: 3
  slug: trustradius-legacy-visitor-insights-api
artifact_total: 49
common:
- group: docs
  href: https://artifacts.apis.io/trustradius/openapi/_original/trustradius-api-openapi.yml
  title: TrustRadius Public API (provider-published, complete)
  type: OpenAPI
  url: openapi/_original/trustradius-api-openapi.yml
- group: agent
  href: https://artifacts.apis.io/trustradius/agentic-access/trustradius-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/trustradius-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/trustradius/security/trustradius-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trustradius-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/trustradius/authentication/trustradius-authentication.yml
  title: ''
  type: Authentication
  url: authentication/trustradius-authentication.yml
- group: design
  href: https://artifacts.apis.io/trustradius/conventions/trustradius-conventions.yml
  title: ''
  type: Conventions
  url: conventions/trustradius-conventions.yml
- group: design
  href: https://artifacts.apis.io/trustradius/errors/trustradius-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/trustradius-problem-types.yml
- group: design
  href: https://artifacts.apis.io/trustradius/lifecycle/trustradius-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/trustradius-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/trustradius/conformance/trustradius-conformance.yml
  title: ''
  type: Conformance
  url: conformance/trustradius-conformance.yml
- group: design
  href: https://artifacts.apis.io/trustradius/data-model/trustradius-data-model.yml
  title: ''
  type: DataModel
  url: data-model/trustradius-data-model.yml
- group: start
  href: https://artifacts.apis.io/trustradius/sandbox/trustradius-sandbox.yml
  title: Live Prism mock provisioned by the TrustRadius developer portal
  type: Sandbox
  url: sandbox/trustradius-sandbox.yml
- group: design
  href: https://artifacts.apis.io/trustradius/components/trustradius-components.yml
  title: ''
  type: Components
  url: components/trustradius-components.yml
- group: build
  href: https://artifacts.apis.io/trustradius/packages/trustradius-packages.yml
  title: ''
  type: Packages
  url: packages/trustradius-packages.yml
- group: agent
  href: https://artifacts.apis.io/trustradius/llms/trustradius-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/trustradius-llms.txt
- group: agent
  href: https://artifacts.apis.io/trustradius/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/trustradius/vocabulary/trustradius-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/trustradius-vocabulary.yml
- group: build
  href: https://artifacts.apis.io/trustradius/examples/trustradius-product-ids-get-example.json
  title: Request/response examples derived from the published OpenAPI (11, one per operation)
  type: Examples
  url: examples/trustradius-product-ids-get-example.json
- group: docs
  href: https://artifacts.apis.io/trustradius/json-schema/trustradius-TrustQuotes.json
  title: JSON Schema extracted from the published OpenAPI components (17 schemas)
  type: JSONSchema
  url: json-schema/trustradius-TrustQuotes.json
- group: design
  href: https://artifacts.apis.io/trustradius/json-structure/trustradius-trustquote-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/trustradius-trustquote-structure.json
- group: design
  href: https://artifacts.apis.io/trustradius/json-ld/trustradius-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/trustradius-context.jsonld
- group: build
  href: https://artifacts.apis.io/trustradius/collections/trustradius-public-api.postman_collection.json
  title: TrustRadius Public API (generated by API Evangelist from the published OpenAPI)
  type: PostmanCollection
  url: collections/trustradius-public-api.postman_collection.json
- group: commercial
  href: https://artifacts.apis.io/trustradius/plans/trustradius-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/trustradius-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/trustradius/rate-limits/trustradius-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/trustradius-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/trustradius/finops/trustradius-finops.yml
  title: ''
  type: FinOps
  url: finops/trustradius-finops.yml
- group: design
  title: Spectral Rules
  type: SpectralRules
  url: https://raw.githubusercontent.com/api-evangelist/trustradius/refs/heads/main/rules/trustradius-rules.yml
- group: company
  title: TrustRadius Website
  type: Website
  url: https://www.trustradius.com/
- group: start
  title: TrustRadius API Documentation
  type: DeveloperPortal
  url: https://apidocs.trustradius.com/
- group: docs
  title: API Documentation
  type: Documentation
  url: https://apidocs.trustradius.com/
- group: docs
  title: TrustRadius API Reference
  type: APIReference
  url: https://apidocs.trustradius.com/docs/public-api/YXBpOjUxMzgzNjA-trust-radius-api
- group: start
  title: TrustRadius API Overview — base URL, authentication and how to test
  type: GettingStarted
  url: https://apidocs.trustradius.com/docs/public-api/ZG9jOjQ1Mg-trust-radius-api
- group: operate
  title: API FAQ — identifiers, rate limit, multi-id syntax
  type: FAQ
  url: https://apidocs.trustradius.com/docs/public-api/ZG9jOjMzODE1NA-faq
- group: auth
  title: Accessing your TrustRadius API key
  type: Authentication
  url: https://trustradius.freshdesk.com/support/solutions/articles/43000639047
- group: operate
  title: TrustRadius Help Center
  type: Support
  url: https://trustradius.freshdesk.com/support/solutions
- group: start
  title: TrustRadius for Vendors
  type: Portal
  url: https://solutions.trustradius.com/
- group: start
  title: TrustRadius Vendor Portal
  type: Login
  url: https://vendor.trustradius.com/
- group: start
  title: Claim Your Profile
  type: SignUp
  url: https://solutions.trustradius.com/claim-your-profile/
- group: commercial
  title: Pricing & Packaging
  type: Pricing
  url: https://solutions.trustradius.com/pricing/
- group: build
  title: Integrations
  type: Integrations
  url: https://solutions.trustradius.com/integrations/
- group: other
  title: Products
  type: Products
  url: https://solutions.trustradius.com/products/
- group: operate
  title: Contact TrustRadius
  type: Contact
  url: https://about.trustradius.com/contact-us
- group: commercial
  title: Terms of Use
  type: TermsOfService
  url: https://www.trustradius.com/legal/terms-of-use
- group: commercial
  title: Privacy Policy
  type: PrivacyPolicy
  url: https://www.trustradius.com/legal/privacy-policy
- group: company
  title: TrustRadius Vendor Blog
  type: Blog
  url: https://solutions.trustradius.com/feed/
- group: other
  title: TrustRadius Resources
  type: Resources
  url: https://solutions.trustradius.com/resources-overview
- group: build
  title: TrustRadius on GitHub
  type: GitHubOrganization
  url: https://github.com/trustradius
- group: company
  title: TrustRadius on LinkedIn
  type: LinkedIn
  url: https://www.linkedin.com/company/trustradius
- group: other
  title: TrustRadius on X (Twitter)
  type: X
  url: https://twitter.com/TrustRadius
created: '2026-05-03'
description: TrustRadius is a B2B buyer intelligence and software review platform that helps technology buyers make confident purchasing decisions and enables vendors to turn verified customer reviews into demand generation. Founded in 2012 and headquartered in Austin, Texas, and now part of HG Insights, TrustRadius hosts in-depth verified reviews averaging 400+ words, and provides vendors with downstream intent data showing which accounts are actively researching their products, competitors, and categories. The TrustRadius Public API is a single read-only REST surface at https://api.trustradius.com/v1 with eleven GET operations across five areas — product identity and scores, downstream intent activity, profile traffic reporting, licensed TrustQuotes review excerpts, and a legacy visitor-insights family. Authentication is one opaque API key in the lowercase x-api-key header, issued per vendor account from the Vendor Portal; the published request budget is 10 requests per second. Intent
  data is designed to be activated in Salesforce, HubSpot, 6sense, Demandbase, LinkedIn, Marketo, and Snowflake.
examples:
- key_count: 8
  name: TrustRadius Account Details Example
  slug: trustradius-account-details-example
- key_count: 8
  name: TrustRadius Get Traffic Page Types Example
  slug: trustradius-get-traffic-page-types-example
- key_count: 8
  name: TrustRadius Get Traffic Products Example
  slug: trustradius-get-traffic-products-example
- key_count: 8
  name: TrustRadius Intent Data Example
  slug: trustradius-intent-data-example
- key_count: 8
  name: TrustRadius Product Ids Get Example
  slug: trustradius-product-ids-get-example
- key_count: 8
  name: TrustRadius Product Scores Example
  slug: trustradius-product-scores-example
- key_count: 8
  name: TrustRadius Tags Get Example
  slug: trustradius-tags-get-example
- key_count: 8
  name: TrustRadius Tqw Pages Get Example
  slug: trustradius-tqw-pages-get-example
- key_count: 8
  name: TrustRadius Trustquotes Get Example
  slug: trustradius-trustquotes-get-example
- key_count: 8
  name: TrustRadius Visitor Insights Report Example
  slug: trustradius-visitor-insights-report-example
- key_count: 8
  name: TrustRadius Visitor Insights Report Pages Get Example
  slug: trustradius-visitor-insights-report-pages-get-example
finops:
- has_sources: true
  method: searched
  name: TrustRadius Finops
  primary_unit: ''
  service_category: B2B Software Reviews
  slug: trustradius-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/trustradius.png
json_schemas:
- name: Account
  property_count: 3
  slug: trustradius-Account
- name: AccountActivity
  property_count: 4
  slug: trustradius-AccountActivity
- name: AccountDetail
  property_count: 1
  slug: trustradius-AccountDetail
- name: Activity
  property_count: 6
  slug: trustradius-Activity
- name: IntentRegistration
  property_count: 5
  slug: trustradius-IntentRegistration
- name: NameValuePair
  property_count: 2
  slug: trustradius-NameValuePair
- name: TrustRadius ProductScores
  property_count: 1
  slug: trustradius-ProductScores
- name: Tags
  property_count: 6
  slug: trustradius-Tags
- name: Traffic Page
  property_count: 9
  slug: trustradius-TrafficPage
- name: Traffic Product
  property_count: 12
  slug: trustradius-TrafficProduct
- name: Trust Quotes
  property_count: 12
  slug: trustradius-TrustQuotes
- name: Visit
  property_count: 2
  slug: trustradius-Visit
- name: VisitDetail
  property_count: 2
  slug: trustradius-VisitDetail
- name: Visitor
  property_count: 3
  slug: trustradius-Visitor
- name: VisitorDetail
  property_count: 1
  slug: trustradius-VisitorDetail
- name: Visitor Insights Company
  property_count: 18
  slug: trustradius-VisitorInsightsCompany
- name: Visitor Insights Pages
  property_count: 22
  slug: trustradius-VisitorInsightsPages
json_structures:
- name: TrustRadius Product Scores Structure
  property_count: 0
  slug: trustradius-product-scores-structure
- name: TrustRadius Trustquote Structure
  property_count: 0
  slug: trustradius-trustquote-structure
jsonld:
- class_count: 19
  name: Trustradius Context
  property_count: 53
  slug: trustradius-context
layout: provider
modified: '2026-08-14'
name: TrustRadius
nav: Providers
network: true
overview: 'TrustRadius publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Product Data API, Downstream Intent Data API, TrustQuotes Content Syndication API, and 2 more. Tagged areas include B2B Software Reviews, Buyer Intelligence, Intent Data, Software Reviews, and Reviews.


  The TrustRadius catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  TrustRadius'' developer surface includes authentication, sandbox, code examples, documentation, API reference, getting-started guide, FAQ, and 39 more developer resources.'
plans:
- name: TrustRadius Plans Pricing
  plan_count: 2
  slug: trustradius-plans-pricing
- name: TrustRadius Price Estimates
  plan_count: 0
  slug: trustradius-price-estimates
random_paper: 26
rate_limits:
- limit_count: 1
  name: TrustRadius Rate Limits
  slug: trustradius-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: TrustRadius — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: trustradius-jsonschema-spectral-rules
- authorship: derived
  effective_rule_count: 55
  extends:
  - spectral:oas
  name: TrustRadius API Rules
  rule_count: 14
  severity_counts:
    error: 5
    hint: 0
    info: 2
    warn: 7
  slug: trustradius-rules
score:
  band: developing
  composite: 53.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 53.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.91
  coverage:
    artifact_dirs: 37
    catalog_earned: 73.0
    catalog_earned_first_party: 16.0
    catalog_gap: 42.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 31.8
    contract_quality: 63.6
    developer_ergonomics: 65.7
    discoverability: 66.1
    operational_transparency: 23.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 53.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/trustradius/trustradius-2026-06-20T195813.png
security:
- kind: authentication
  name: TrustRadius Authentication
  slug: trustradius-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: TrustRadius Domain Security
  slug: trustradius-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 4
skills:
- name: trustradius-pull-downstream-intent
  slug: trustradius-pull-downstream-intent
  url: https://artifacts.apis.io/trustradius/skills/trustradius-pull-downstream-intent.md
- name: trustradius-report-profile-traffic
  slug: trustradius-report-profile-traffic
  url: https://artifacts.apis.io/trustradius/skills/trustradius-report-profile-traffic.md
- name: trustradius-resolve-product-ids
  slug: trustradius-resolve-product-ids
  url: https://artifacts.apis.io/trustradius/skills/trustradius-resolve-product-ids.md
- name: trustradius-syndicate-trustquotes
  slug: trustradius-syndicate-trustquotes
  url: https://artifacts.apis.io/trustradius/skills/trustradius-syndicate-trustquotes.md
slug: trustradius
tags:
- B2B Software Reviews
- Buyer Intelligence
- Intent Data
- Software Reviews
- Reviews
- Product Reviews
- Content Syndication
- Account Based Marketing
- Marketing
- Analytics
website: https://www.trustradius.com/
---
