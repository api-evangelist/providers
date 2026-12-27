---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: true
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
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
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
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 1
  name: SerpResult Agentic Access
  operation_count: 21
  slug: serpresult-com-agentic-access
  summary_line: 21 operations · 10 acting · 1 human-in-the-loop
api_count: 2
apis:
- baseURL: https://api.serpresult.com
  baseurl_source: declared
  description: The account behind the calling credential. Accepts an API key or a session cookie. Costs no credits.
  name: SerpResult Account API
  phrasing_intents:
  - id: getMe
    intent: Get the account behind my credential
    question: Which plan is my API key on and how many credits are left?
  phrasing_ops: 1
  slug: serpresult-com-account-api
- baseURL: https://api.serpresult.com
  baseurl_source: declared
  description: Mint, list, rename, rotate and revoke secret keys. Session only.
  name: SerpResult API keys API
  phrasing_intents:
  - id: listApiKeys
    intent: List my API keys
    question: Which API keys does my account have?
  - id: createApiKey
    intent: Create an API key
    question: How do I mint a new API key for my account?
  - id: renameApiKey
    intent: Rename an API key
    question: Can I change the label on an existing API key?
  - id: revokeApiKey
    intent: Revoke an API key
    question: How do I stop an API key from authenticating?
  - id: rotateApiKey
    intent: Rotate an API key
    question: How do I replace a leaked API key with a new one?
  phrasing_ops: 5
  slug: serpresult-com-api-keys-api
- baseURL: https://api.serpresult.com
  baseurl_source: declared
  description: The account's plan, where it stands against its quota, and buying or moving between plans through Polar. Session only.
  name: SerpResult Billing API
  phrasing_intents:
  - id: billingSummary
    intent: Get plan, quota and upgrade options
    question: Which plan am I on and how much quota have I used?
  - id: billingCheckout
    intent: Start a plan purchase
    question: How do I upgrade my plan through the checkout?
  - id: billingCreditsCheckout
    intent: Buy a credit pack
    question: Can I buy more credits without a subscription?
  - id: billingPortal
    intent: Open the customer portal
    question: Where can I manage my payment methods and invoices?
  - id: billingChangePlan
    intent: Switch an existing subscription to another plan
    question: How do I move my subscription to a different plan?
  phrasing_ops: 5
  slug: serpresult-com-billing-api
- baseURL: https://api.serpresult.com
  baseurl_source: declared
  conformant_ops: 2
  description: Unauthenticated service endpoints.
  name: SerpResult Meta API
  phrasing_intents:
  - id: health
    intent: Check that the API is up
    question: Is the SerpResult API up right now?
  - id: openapiDocument
    intent: Get the API reference
    question: Where is the OpenAPI document that describes the search endpoints?
  phrasing_ops: 2
  slug: serpresult-com-meta-api
- baseURL: https://api.serpresult.com
  baseurl_source: declared
  description: The metered search endpoints. Accept an API key, a session cookie, the demo header or the marketplace proxy.
  name: SerpResult Search API
  phrasing_intents:
  - id: query
    intent: Run one search
    question: How do I run a single search and get the top organic results back?
  - id: bulk
    intent: Run up to 50 searches in one request
    question: Can I send a batch of up to 50 searches in a single request?
  phrasing_ops: 2
  slug: serpresult-com-search-api
- baseURL: https://api.serpresult.com
  baseurl_source: declared
  description: Account-wide reporting read off the query log. Session only.
  name: SerpResult Usage API
  phrasing_intents:
  - id: usageSummary
    intent: Summarize API usage over a date range
    question: How many queries has my account run in the last 30 days?
  - id: recentQueries
    intent: List my most recent queries
    question: What were my latest few queries, served or refused?
  - id: queryHistory
    intent: Page through my full query history
    question: Can I see every query my account made, newest first?
  phrasing_ops: 3
  slug: serpresult-com-usage-api
artifact_total: 32
common:
- group: other
  href: https://artifacts.apis.io/serpresult-com/capabilities/serpresult-com-capability-edges.yml
  title: SerpResult Business Capability Map
  type: CapabilityMap
  url: capabilities/serpresult-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/serpresult-com/agentic-access/serpresult-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/serpresult-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/serpresult-com/rate-limits/serpresult-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/serpresult-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/serpresult-com/plans/serpresult-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/serpresult-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/serpresult-com/rules/serpresult-com-rules.yml
  title: ''
  type: Spectral
  url: rules/serpresult-com-rules.yml
- group: design
  href: https://artifacts.apis.io/serpresult-com/json-ld/serpresult-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/serpresult-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/serpresult-com/vocabulary/serpresult-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/serpresult-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/serpresult-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/serpresult-com/data-model/serpresult-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/serpresult-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/serpresult-com/authentication/serpresult-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/serpresult-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/serpresult-com/lifecycle/serpresult-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/serpresult-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/serpresult-com/errors/serpresult-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/serpresult-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/serpresult-com/conformance/serpresult-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/serpresult-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/serpresult-com/llms/serpresult-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/serpresult-com-llms.txt
- group: other
  href: https://artifacts.apis.io/serpresult-com/hosts/serpresult-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/serpresult-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/serpresult-com/vendors/serpresult-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/serpresult-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/serpresult-com/security/serpresult-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/serpresult-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://serpresult.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://app.serpresult.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.serpresult.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.serpresult.com/api/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.serpresult.com/help/getting-started/
- group: operate
  title: ''
  type: Support
  url: https://docs.serpresult.com/help/
- group: commercial
  title: ''
  type: Pricing
  url: https://serpresult.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.serpresult.com/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://serpresult.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://serpresult.com/legal/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://serpresult.com/status
- group: commercial
  href: https://artifacts.apis.io/serpresult-com/terms/serpresult-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/serpresult-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/serpresult-com/privacy/serpresult-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/serpresult-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/serpresult-com/eligibility/serpresult-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/serpresult-com-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/serpresult-com/data-license/serpresult-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/serpresult-com-data-license.yml
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://api.serpresult.com/openapi.json
  - status: null
    url: https://docs.serpresult.com/openapi.json
  - status: 401
    url: https://api.serpresult.com/mcp
  - status: 200
    url: https://serpresult.com/
  reason: partner-login
  state: gated
created: '2026-10-31'
description: SerpResult is a SERP API that returns the organic results of a Google, Bing, DuckDuckGo, Yahoo, Brave or Yandex search as JSON over one HTTP call, resolved from any of 193 countries. It provides a simple REST endpoint to query search engine results, supporting parameters for location, language, device type, and safe search. The service includes rate limiting, bulk query capabilities, and detailed result fields such as titles, snippets, URLs, and rich snippets. SerpResult aims to help developers, marketers, and data analysts integrate search data into applications without scraping.
finops:
- has_sources: true
  method: derived
  name: SerpResult Finops
  primary_unit: ''
  service_category: ''
  slug: serpresult-com-finops
  template: true
image: https://www.serpresult.com/brand/logo.png
json_schemas:
- name: ApiKeyResponse
  property_count: 1
  slug: serpresult-com-api-key-response
- name: BillingSummaryResponse
  property_count: 9
  slug: serpresult-com-billing-summary-response
- name: BulkRequest
  property_count: 5
  slug: serpresult-com-bulk-request
- name: BulkResponse
  property_count: 5
  slug: serpresult-com-bulk-response
- name: CreateApiKeyRequest
  property_count: 2
  slug: serpresult-com-create-api-key-request
- name: ListApiKeysResponse
  property_count: 1
  slug: serpresult-com-list-api-keys-response
- name: Me
  property_count: 4
  slug: serpresult-com-me
- name: MintedApiKeyResponse
  property_count: 2
  slug: serpresult-com-minted-api-key-response
- name: RenameApiKeyRequest
  property_count: 1
  slug: serpresult-com-rename-api-key-request
- name: SearchResponse
  property_count: 7
  slug: serpresult-com-search-response
- name: UsageSummaryResponse
  property_count: 7
  slug: serpresult-com-usage-summary-response
jsonld:
- class_count: 44
  name: Serpresult Com Context
  property_count: 89
  slug: serpresult-com-context
layout: provider
modified: '2026-10-31'
name: SerpResult
nav: Providers
network: true
overview: 'SerpResult publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Account API, API keys API, Billing API, and 3 more. Tagged areas include Search, SERP, Data, JSON, and Cloud.


  The SerpResult catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  SerpResult''s developer surface includes authentication, documentation, API reference, getting-started guide, support, pricing, signup flow, and 25 more developer resources.'
plans:
- name: SerpResult Plans Pricing
  plan_count: 4
  slug: serpresult-com-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 4
  name: SerpResult Rate Limits
  slug: serpresult-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 56
  extends:
  - spectral:oas
  name: SerpResult API Rules
  rule_count: 15
  severity_counts:
    error: 11
    hint: 0
    info: 1
    warn: 3
  slug: serpresult-com-rules
score:
  band: strong
  composite: 57.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 57.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.33
  coverage:
    artifact_dirs: 37
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 22.0
    contract_quality: 76.4
    developer_ergonomics: 50.5
    discoverability: 73.2
    operational_transparency: 42.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 57.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/serpresult-com/serpresult-com-2026-11-03T143053.png
security:
- kind: authentication
  name: SerpResult Authentication
  slug: serpresult-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: SerpResult Domain Security
  slug: serpresult-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 7
skills:
- name: serpresult-com-billing-purchase
  slug: serpresult-com-billing-purchase
  url: https://artifacts.apis.io/serpresult-com/skills/serpresult-com-billing-purchase.md
- name: bulk
  slug: serpresult-com-bulk-skill
  url: https://artifacts.apis.io/serpresult-com/skills/serpresult-com-bulk-skill.md
- name: getme
  slug: serpresult-com-getme-skill
  url: https://artifacts.apis.io/serpresult-com/skills/serpresult-com-getme-skill.md
- name: serpresult-com-manage-api-keys
  slug: serpresult-com-manage-api-keys
  url: https://artifacts.apis.io/serpresult-com/skills/serpresult-com-manage-api-keys.md
- name: query
  slug: serpresult-com-query-skill
  url: https://artifacts.apis.io/serpresult-com/skills/serpresult-com-query-skill.md
- name: serpresult-com-search-multiple
  slug: serpresult-com-search-multiple
  url: https://artifacts.apis.io/serpresult-com/skills/serpresult-com-search-multiple.md
- name: usage-summary
  slug: serpresult-com-usage-summary-skill
  url: https://artifacts.apis.io/serpresult-com/skills/serpresult-com-usage-summary-skill.md
slug: serpresult-com
tags:
- Search
- SERP
- Data
- JSON
- Cloud
website: https://serpresult.com/
---
