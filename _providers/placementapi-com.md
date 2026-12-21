---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: false
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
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
    pagination_ratio: paginated
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 39.5
  scored_at: '2026-12-20'
agentic_access:
- acting_count: 25
  human_in_the_loop: 2
  name: placementapi-com Agentic Access
  operation_count: 49
  slug: placementapi-com-agentic-access
  summary_line: 49 operations · 25 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.placementapi.com
  baseurl_source: declared
  description: Balance, spend limits, keys, briefs and automation.
  name: placementapi-com Account API
  slug: placementapi-com-account-api
- baseURL: https://api.placementapi.com
  baseurl_source: declared
  description: Search inventory, inspect a publisher, read market context.
  name: placementapi-com Catalogue API
  slug: placementapi-com-catalogue-api
- baseURL: https://api.placementapi.com
  baseurl_source: declared
  description: Card checkout for a basket, with or without an account.
  name: placementapi-com Checkout API
  slug: placementapi-com-checkout-api
- baseURL: https://api.placementapi.com
  baseurl_source: declared
  description: Read-only comparison of a basket captured elsewhere (Perch). No ordering, no writes.
  name: placementapi-com Comparison API
  slug: placementapi-com-comparison-api
- baseURL: https://api.placementapi.com
  baseurl_source: declared
  description: Articles for placements where the buyer supplies or commissions copy.
  name: placementapi-com Content API
  slug: placementapi-com-content-api
- baseURL: https://api.placementapi.com
  baseurl_source: declared
  conformant_ops: 1
  description: Service banner, health and field semantics.
  name: placementapi-com Meta API
  slug: placementapi-com-meta-api
- baseURL: https://api.placementapi.com
  baseurl_source: declared
  description: Place, list, cancel and follow orders. Requires the `order` scope to spend.
  name: placementapi-com Orders API
  slug: placementapi-com-orders-api
- baseURL: https://api.placementapi.com
  baseurl_source: declared
  description: Briefs in, costed and held baskets out.
  name: placementapi-com Planning API
  slug: placementapi-com-planning-api
- baseURL: https://api.placementapi.com
  baseurl_source: declared
  description: Target profiles, gap maps and keyword winners (DataForSEO-backed).
  name: placementapi-com Research API
  slug: placementapi-com-research-api
- baseURL: https://api.placementapi.com
  baseurl_source: declared
  description: A customer's own retained Search Console rows. Read-only, never shared.
  name: placementapi-com Search Console API
  slug: placementapi-com-search-console-api
artifact_total: 35
common:
- group: other
  href: https://artifacts.apis.io/placementapi-com/capabilities/placementapi-com-capability-edges.yml
  title: placementapi-com Business Capability Map
  type: CapabilityMap
  url: capabilities/placementapi-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/placementapi-com/agentic-access/placementapi-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/placementapi-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/placementapi-com/rate-limits/placementapi-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/placementapi-com-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/placementapi-com/rules/placementapi-com-rules.yml
  title: ''
  type: Spectral
  url: rules/placementapi-com-rules.yml
- group: design
  href: https://artifacts.apis.io/placementapi-com/json-ld/placementapi-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/placementapi-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/placementapi-com/vocabulary/placementapi-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/placementapi-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/placementapi-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/placementapi-com/data-model/placementapi-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/placementapi-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/placementapi-com/conventions/placementapi-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/placementapi-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/placementapi-com/conventions/placementapi-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/placementapi-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/placementapi-com/authentication/placementapi-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/placementapi-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/placementapi-com/scopes/placementapi-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/placementapi-com-scopes.yml
- group: design
  href: https://artifacts.apis.io/placementapi-com/errors/placementapi-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/placementapi-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/placementapi-com/conformance/placementapi-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/placementapi-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/placementapi-com/llms/placementapi-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/placementapi-com-llms.txt
- group: other
  href: https://artifacts.apis.io/placementapi-com/hosts/placementapi-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/placementapi-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/placementapi-com/vendors/placementapi-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/placementapi-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/placementapi-com/packages/placementapi-com-packages.yml
  title: ''
  type: SDKs
  url: packages/placementapi-com-packages.yml
- group: build
  href: https://artifacts.apis.io/placementapi-com/packages/placementapi-com-packages.yml
  title: ''
  type: Packages
  url: packages/placementapi-com-packages.yml
- group: auth
  href: https://artifacts.apis.io/placementapi-com/security/placementapi-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/placementapi-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://placementapi.com/
- group: docs
  title: ''
  type: APIReference
  url: https://placementapi.com/openapi.json
- group: commercial
  title: ''
  type: Pricing
  url: https://placementapi.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://placementapi.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://placementapi.com/privacy
- group: start
  title: ''
  type: SignUp
  url: https://placementapi.com/signup
- group: commercial
  href: https://artifacts.apis.io/placementapi-com/terms/placementapi-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/placementapi-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/placementapi-com/privacy/placementapi-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/placementapi-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/placementapi-com/eligibility/placementapi-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/placementapi-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/placementapi-com/ai-preferences/placementapi-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/placementapi-com-ai-preferences.yml
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://placementapi.com/openapi.json
  - status: null
    url: https://api.placementapi.com/openapi.json
  - status: 200
    url: https://placementapi.com/mcp
  - status: 200
    url: https://api.placementapi.com/mcp
  - status: 200
    url: https://placementapi.com/
  reason: partner-login
  state: gated
created: '2026-10-30'
description: Placement API aggregates backlink placement inventory from multiple suppliers into a normalized catalogue, deduplicated by domain, and lets software purchase from it programmatically. It offers AI agents the ability to buy backlinks across 10 suppliers, with deduplication, verified metrics, and real turnaround times. Prices are expressed in prepaid credits (1 credit = 1 US cent). The service provides endpoints for quoting, ordering, content handling, and post‑placement outcome tracking, all via a RESTful API documented with OpenAPI. The company behind the service is Future Bets, Inc., operating under the brand Placement API.
image: https://placementapi.com/opengraph-image?2bee39213984a5f6
json_schemas:
- name: AnchorPlan
  property_count: 1
  slug: placementapi-com-anchor-plan
- name: BasketCompareRequest
  property_count: 2
  slug: placementapi-com-basket-compare-request
- name: BasketCompareResponse
  property_count: 4
  slug: placementapi-com-basket-compare-response
- name: Brief
  property_count: 26
  slug: placementapi-com-brief
- name: ContentBody
  property_count: 5
  slug: placementapi-com-content-body
- name: ContentSpec
  property_count: 5
  slug: placementapi-com-content-spec
- name: ContentValidation
  property_count: 6
  slug: placementapi-com-content-validation
- name: Offer
  property_count: 25
  slug: placementapi-com-offer
- name: Order
  property_count: 27
  slug: placementapi-com-order
- name: OrderStatus
  property_count: 0
  slug: placementapi-com-order-status
- name: QuoteLine
  property_count: 34
  slug: placementapi-com-quote-line
- name: Quote
  property_count: 21
  slug: placementapi-com-quote
- name: Site
  property_count: 15
  slug: placementapi-com-site
- name: StandingOrder
  property_count: 17
  slug: placementapi-com-standing-order
jsonld:
- class_count: 37
  name: Placementapi Com Context
  property_count: 237
  slug: placementapi-com-context
layout: provider
modified: '2026-10-30'
name: placementapi-com
nav: Providers
network: true
overview: 'placementapi-com publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Account API, Catalogue API, Checkout API, and 7 more. Tagged areas include Company, Artificial Intelligence, SEO, Marketing, and Backlinks.


  The placementapi-com catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  placementapi-com''s developer surface includes authentication, API reference, pricing, signup flow, and 26 more developer resources.'
plans:
- name: placementapi-com Plans Pricing
  plan_count: 0
  slug: placementapi-com-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 2
  name: placementapi-com Rate Limits
  slug: placementapi-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 59
  extends:
  - spectral:oas
  name: placementapi-com API Rules
  rule_count: 18
  severity_counts:
    error: 11
    hint: 0
    info: 3
    warn: 4
  slug: placementapi-com-rules
scopes:
- name: placementapi-com Scopes
  scope_count: 2
  slug: placementapi-com-scopes
  summary_line: 2 scopes
score:
  band: developing
  composite: 46.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.8
      facet: regulatory
      mean: 15.1
      score: 27.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 45.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.81
  coverage:
    artifact_dirs: 36
    catalog_earned: 64.8
    catalog_earned_first_party: 0.0
    catalog_gap: 50.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.2
  facets:
    access_clarity: 48.9
    contract_governance: 22.0
    contract_quality: 75.9
    developer_ergonomics: 31.9
    discoverability: 73.2
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 46.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.1
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/placementapi-com/placementapi-com-2026-11-03T141248.png
security:
- kind: authentication
  name: placementapi-com Authentication
  slug: placementapi-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: placementapi-com Domain Security
  slug: placementapi-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: catalogue
  slug: placementapi-com-catalogue
- name: content
  slug: placementapi-com-content
- name: orders
  slug: placementapi-com-orders
slug: placementapi-com
tags:
- Company
- Artificial Intelligence
- SEO
- Marketing
- Backlinks
- Automation
- Technology
website: https://placementapi.com/
---
