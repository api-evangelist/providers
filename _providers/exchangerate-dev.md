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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: false
    consent_identity: signal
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
    openapi_examples: false
    operation_distinctiveness: false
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 35.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 15
  human_in_the_loop: 1
  name: exchangerate-dev Agentic Access
  operation_count: 46
  slug: exchangerate-dev-agentic-access
  summary_line: 46 operations · 15 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.exchangerate.dev
  baseurl_source: declared
  description: The Account API from exchangerate-dev — 6 operation(s) for account.
  name: exchangerate-dev Account API
  phrasing_intents:
  - id: provision_v1_account_provision_post
    intent: Onboard an organization and issue its first API key
    question: How do I get an API key for my organization?
  - id: account_checkout_v1_account_checkout_post
    intent: Open the billing checkout for the signed-in key
    question: How do I upgrade the plan for the API key I'm signed in with?
  - id: account_checkout_session_v1_account_checkout_session_post
    intent: Open the website checkout for the signed-in user
    question: How do I upgrade my plan through the website checkout?
  - id: account_v1_account_get
    intent: Get my account summary
    question: What is my organization's monthly usage?
  - id: delete_account_v1_account_delete
    intent: Delete my account and subscription
    question: How do I delete my account and subscription?
  - id: account_usage_daily_v1_account_usage_daily_get
    intent: Get daily usage for the signed-in dashboard session
    question: How many requests did my account make each day?
  - id: list_named_keys_v1_account_keys_get
    intent: List my named API keys
    question: Which named API keys does my organization have?
  - id: manage_named_key_v1_account_keys_post
    intent: Create, rotate or revoke a named API key
    question: How do I rotate an existing named key?
  phrasing_ops: 8
  slug: exchangerate-dev-account-api
- baseURL: https://api.exchangerate.dev
  baseurl_source: declared
  description: The Consent API from exchangerate-dev — 1 operation(s) for consent.
  name: exchangerate-dev Consent API
  phrasing_intents:
  - id: record_consent_v1_consent_post
    intent: Record a user's policy acceptance
    question: How do I record that the current user accepted a policy?
  phrasing_ops: 1
  slug: exchangerate-dev-consent-api
- baseURL: https://api.exchangerate.dev
  baseurl_source: declared
  description: The Convert API from exchangerate-dev — 3 operation(s) for convert.
  name: exchangerate-dev Convert API
  phrasing_intents:
  - id: convert_v1_convert__from_ccy___to_ccy___amount__get
    intent: Convert an amount from one currency to another
    question: How do I convert a specific amount from USD to EUR?
  - id: convert_v1_convert__from_ccy___to_ccy__get
    intent: Get the conversion rate between two currencies
    question: What is the current exchange rate between USD and CAD?
  - id: convert_batch_v1_convert_post
    intent: Convert several currency pairs in one request
    question: Can I convert a list of currency pairs in a single request?
  phrasing_ops: 3
  slug: exchangerate-dev-convert-api
- baseURL: https://api.exchangerate.dev
  baseurl_source: declared
  description: The Currencies API from exchangerate-dev — 1 operation(s) for currencies.
  name: exchangerate-dev Currencies API
  phrasing_intents:
  - id: currencies_v1_currencies_get
    intent: List supported currencies
    question: Which currencies does the exchange rate service support?
  phrasing_ops: 1
  slug: exchangerate-dev-currencies-api
- baseURL: https://api.exchangerate.dev
  baseurl_source: declared
  description: The Exchangerate.dev API from exchangerate-dev — 2 operation(s) for exchangerate.dev.
  name: exchangerate-dev Exchangerate.dev API
  phrasing_intents:
  - id: historical_v1__date___path_base__get
    intent: Get a historical rate for one currency pair
    question: What was the exchange rate between two currencies on a past date?
  - id: historical_v1__date__get
    intent: Get all historical rates for a date
    question: What were all the historical exchange rates for a given day?
  phrasing_ops: 2
  slug: exchangerate-dev-exchangerate-dev-api
- baseURL: https://api.exchangerate.dev
  baseurl_source: declared
  description: The Health API from exchangerate-dev — 1 operation(s) for health.
  name: exchangerate-dev Health API
  phrasing_intents:
  - id: health_health_get
    intent: Check the exchange rate service health
    question: Is the exchange rate service up and responding?
  phrasing_ops: 1
  slug: exchangerate-dev-health-api
- baseURL: https://api.exchangerate.dev
  baseurl_source: declared
  description: The Indices API from exchangerate-dev — 2 operation(s) for indices.
  name: exchangerate-dev Indices API
  phrasing_intents:
  - id: index_snapshot_v1_indices__index_slug__get
    intent: Get a currency index snapshot
    question: What is the current value of a currency index?
  - id: index_timeseries_v1_indices__index_slug__timeseries_get
    intent: Get a currency index timeseries
    question: Can I get historical values for a currency index over a date range?
  phrasing_ops: 2
  slug: exchangerate-dev-indices-api
- baseURL: https://api.exchangerate.dev
  baseurl_source: declared
  description: The Keys API from exchangerate-dev — 2 operation(s) for keys.
  name: exchangerate-dev Keys API
  phrasing_intents:
  - id: rotate_key_v1_keys_rotate_post
    intent: Rotate my API key
    question: How do I rotate my API key and get a new one?
  - id: revoke_key_v1_keys_delete
    intent: Revoke my API key
    question: How do I revoke my API key immediately?
  phrasing_ops: 2
  slug: exchangerate-dev-keys-api
- baseURL: https://api.exchangerate.dev
  baseurl_source: declared
  description: The Latest API from exchangerate-dev — 2 operation(s) for latest.
  name: exchangerate-dev Latest API
  phrasing_intents:
  - id: latest_v1_latest__path_base__get
    intent: Get the latest exchange rate for a base currency
    question: What is the latest exchange rate for EUR against USD?
  - id: latest_v1_latest_get
    intent: Get the latest exchange rate
    question: What is the current exchange rate from USD to EUR?
  phrasing_ops: 2
  slug: exchangerate-dev-latest-api
- baseURL: https://api.exchangerate.dev
  baseurl_source: declared
  description: The Official API from exchangerate-dev — 15 operation(s) for official.
  name: exchangerate-dev Official API
  phrasing_intents:
  - id: evidence_v1_official_evidence__lookup_id__get
    intent: Look up an official rate publication
    question: How do I check the evidence behind an official rate publication?
  - id: countries_v1_official_get
    intent: List countries with official rates
    question: Which countries have official exchange rates published?
  - id: changes_v1_official_changes_get
    intent: List new or corrected official rate publications
    question: What official rate publications were added or corrected since a given time?
  - id: country_v1_official__country__get
    intent: Get official rate information for a country
    question: What official exchange rates does a country publish?
  - id: table_info_v1_official__country___rate_type__get
    intent: Get official rate table metadata
    question: What is the name and description of an official rate table?
  - id: rate_v1_official__country___rate_type__rate__base___quote__get
    intent: Get an official exchange rate
    question: What is the official exchange rate between two currencies?
  - id: convert_v1_official__country___rate_type__convert__base___quote___amount__get
    intent: Convert an amount using an official rate
    question: How do I convert an amount from one currency to another with official rates?
  - id: convert_batch_v1_official__country___rate_type__convert_post
    intent: Convert many amounts in one request
    question: Can I convert a batch of invoice lines in a single request?
  phrasing_ops: 15
  slug: exchangerate-dev-official-api
- baseURL: https://api.exchangerate.dev
  baseurl_source: declared
  description: The Range API from exchangerate-dev — 1 operation(s) for range.
  name: exchangerate-dev Range API
  phrasing_intents:
  - id: range_endpoint_v1_range_get
    intent: Get a range of exchange rates
    question: Can I get exchange rates for a date range?
  phrasing_ops: 1
  slug: exchangerate-dev-range-api
- baseURL: https://api.exchangerate.dev
  baseurl_source: declared
  description: The Rate API from exchangerate-dev — 1 operation(s) for rate.
  name: exchangerate-dev Rate API
  phrasing_intents:
  - id: rate_v1_rate__slug__get
    intent: Get a currency exchange rate
    question: What is the current exchange rate between two currencies?
  phrasing_ops: 1
  slug: exchangerate-dev-rate-api
- baseURL: https://api.exchangerate.dev
  baseurl_source: declared
  description: The Status API from exchangerate-dev — 1 operation(s) for status.
  name: exchangerate-dev Status API
  phrasing_intents:
  - id: status_status_get
    intent: Check the rate service status
    question: Is the exchange rate service up and responding?
  phrasing_ops: 1
  slug: exchangerate-dev-status-api
- baseURL: https://api.exchangerate.dev
  baseurl_source: declared
  description: The webhooks API from exchangerate-dev — 4 operation(s) for webhooks.
  name: exchangerate-dev Webhooks API
  phrasing_intents:
  - id: list_webhooks_v1_account_webhooks_get
    intent: List my webhook endpoints
    question: Which webhook endpoints have I registered?
  - id: create_webhook_v1_account_webhooks_post
    intent: Register a webhook endpoint
    question: How do I get rate change events pushed to my server?
  - id: delete_webhook_v1_account_webhooks__endpoint_id__delete
    intent: Delete a webhook endpoint
    question: How do I stop a webhook from receiving events?
  - id: rotate_secret_v1_account_webhooks__endpoint_id__rotate_secret_post
    intent: Rotate a webhook secret
    question: How do I rotate the signing secret on a webhook?
  - id: send_test_v1_account_webhooks__endpoint_id__test_post
    intent: Send a test event to a webhook
    question: Can I test that my webhook receives events?
  phrasing_ops: 5
  slug: exchangerate-dev-webhooks-api
- baseURL: https://api.exchangerate.dev
  baseurl_source: declared
  description: The Time Series API from exchangerate-dev — 1 operation(s) for time series.
  name: exchangerate-dev Time Series API
  phrasing_intents:
  - id: timeseries_endpoint_v1_timeseries_get
    intent: Get a currency exchange rate time series
    question: Can I get a time series of exchange rates between two currencies over a period?
  phrasing_ops: 1
  slug: exchangerate-dev-time-series-api
artifact_total: 46
common:
- group: other
  href: https://artifacts.apis.io/exchangerate-dev/capabilities/exchangerate-dev-capability-edges.yml
  title: exchangerate-dev Business Capability Map
  type: CapabilityMap
  url: capabilities/exchangerate-dev-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/exchangerate-dev/agentic-access/exchangerate-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/exchangerate-dev-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/exchangerate-dev/rate-limits/exchangerate-dev-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/exchangerate-dev-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/exchangerate-dev/plans/exchangerate-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/exchangerate-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/exchangerate-dev/rules/exchangerate-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/exchangerate-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/exchangerate-dev/json-ld/exchangerate-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/exchangerate-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/exchangerate-dev/vocabulary/exchangerate-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/exchangerate-dev-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/exchangerate-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/exchangerate-dev/data-model/exchangerate-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/exchangerate-dev-data-model.yml
- group: auth
  title: ''
  type: Security
  url: https://exchangerate.dev/terms
- group: auth
  href: https://artifacts.apis.io/exchangerate-dev/authentication/exchangerate-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/exchangerate-dev-authentication.yml
- group: design
  href: https://artifacts.apis.io/exchangerate-dev/lifecycle/exchangerate-dev-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/exchangerate-dev-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/exchangerate-dev/errors/exchangerate-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/exchangerate-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/exchangerate-dev/conformance/exchangerate-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/exchangerate-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/exchangerate-dev/llms/exchangerate-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/exchangerate-dev-llms.txt
- group: auth
  href: https://artifacts.apis.io/exchangerate-dev/well-known/exchangerate-dev-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/exchangerate-dev-security.txt
- group: auth
  href: https://artifacts.apis.io/exchangerate-dev/well-known/exchangerate-dev-narwhalapi-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/exchangerate-dev-narwhalapi-security.txt
- group: auth
  href: https://artifacts.apis.io/exchangerate-dev/well-known/exchangerate-dev-goldprice-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/exchangerate-dev-goldprice-security.txt
- group: agent
  href: https://artifacts.apis.io/exchangerate-dev/well-known/exchangerate-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/exchangerate-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/exchangerate-dev/hosts/exchangerate-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/exchangerate-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/exchangerate-dev/vendors/exchangerate-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/exchangerate-dev-vendors.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.exchangerate.dev</code
- group: auth
  href: https://artifacts.apis.io/exchangerate-dev/security/exchangerate-dev-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/exchangerate-dev-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/exchangerate-dev/security/exchangerate-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/exchangerate-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://exchangerate.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://exchangerate.dev/docs
- group: docs
  title: ''
  type: APIReference
  url: https://exchangerate.dev/docs/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://exchangerate.dev/docs/quickstart
- group: company
  title: ''
  type: Blog
  url: https://exchangerate.dev/blog/currency-exchange-rate-api-guide
- group: commercial
  title: ''
  type: Pricing
  url: https://exchangerate.dev/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://exchangerate.dev/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://exchangerate.dev/terms
- group: start
  title: ''
  type: SignUp
  url: https://exchangerate.dev/signup
- group: operate
  title: ''
  type: StatusPage
  url: https://exchangerate.dev/status
- group: commercial
  href: https://artifacts.apis.io/exchangerate-dev/terms/exchangerate-dev-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/exchangerate-dev-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/exchangerate-dev/privacy/exchangerate-dev-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/exchangerate-dev-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/exchangerate-dev/eligibility/exchangerate-dev-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/exchangerate-dev-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/exchangerate-dev/ai-preferences/exchangerate-dev-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/exchangerate-dev-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/exchangerate-dev/data-license/exchangerate-dev-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/exchangerate-dev-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://exchangerate.dev/.well-known/agent-skills/index.json
created: '2026-10-30'
description: ExchangeRate.dev provides a RESTful JSON API delivering current and historical foreign exchange rates for developers. It covers over 10,000 currency pairs across 144 currencies, offering live market data with source timestamps and optional historical look‑back. The free tier grants 5,000 requests per month without requiring a credit card, while paid plans unlock higher limits and premium features. Documentation includes quickstart guides, API reference, pricing, status, and legal pages.
finops:
- has_sources: true
  method: derived
  name: exchangerate-dev Finops
  primary_unit: subscription
  service_category: ''
  slug: exchangerate-dev-finops
  template: false
image: https://exchangerate.dev/og.jpg
json_schemas:
- name: AccountResponse
  property_count: 7
  slug: exchangerate-dev-account-response
- name: ApiKeyCreatedResponse
  property_count: 5
  slug: exchangerate-dev-api-key-created-response
- name: CheckoutRequest
  property_count: 2
  slug: exchangerate-dev-checkout-request
- name: ConsentRequest
  property_count: 1
  slug: exchangerate-dev-consent-request
- name: ConsentResponse
  property_count: 3
  slug: exchangerate-dev-consent-response
- name: ConvertBatch
  property_count: 1
  slug: exchangerate-dev-convert-batch
- name: ConvertResponse
  property_count: 15
  slug: exchangerate-dev-convert-response
- name: _CreateBody
  property_count: 4
  slug: exchangerate-dev-create-body
- name: CurrenciesResponse
  property_count: 2
  slug: exchangerate-dev-currencies-response
- name: DailyUsageResponse
  property_count: 8
  slug: exchangerate-dev-daily-usage-response
- name: GainLoss
  property_count: 5
  slug: exchangerate-dev-gain-loss
- name: HistoricalResponse
  property_count: 12
  slug: exchangerate-dev-historical-response
- name: IndexSnapshotResponse
  property_count: 15
  slug: exchangerate-dev-index-snapshot-response
- name: IndexTimeseriesResponse
  property_count: 13
  slug: exchangerate-dev-index-timeseries-response
- name: LatestResponse
  property_count: 12
  slug: exchangerate-dev-latest-response
- name: NamedKeyRequest
  property_count: 4
  slug: exchangerate-dev-named-key-request
- name: ProvisionRequest
  property_count: 3
  slug: exchangerate-dev-provision-request
- name: RangeResponse
  property_count: 8
  slug: exchangerate-dev-range-response
- name: RateResponse
  property_count: 14
  slug: exchangerate-dev-rate-response
- name: TimeseriesResponse
  property_count: 10
  slug: exchangerate-dev-timeseries-response
jsonld:
- class_count: 42
  name: Exchangerate Dev Context
  property_count: 107
  slug: exchangerate-dev-context
layout: provider
modified: '2026-10-30'
name: exchangerate-dev
nav: Providers
network: true
overview: 'exchangerate-dev publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 15 APIs, including Account API, Consent API, Convert API, and 12 more. Tagged areas include Company, Finance, Currency, and Exchange Rates.


  The exchangerate-dev catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  exchangerate-dev''s developer surface includes authentication, documentation, API reference, getting-started guide, engineering blog, pricing, signup flow, and 33 more developer resources.'
plans:
- name: exchangerate-dev Plans Pricing
  plan_count: 4
  slug: exchangerate-dev-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 8
  name: exchangerate-dev Rate Limits
  slug: exchangerate-dev-rate-limits
rules:
- authorship: generated
  effective_rule_count: 52
  extends:
  - spectral:oas
  name: exchangerate-dev API Rules
  rule_count: 11
  severity_counts:
    error: 9
    hint: 0
    info: 1
    warn: 1
  slug: exchangerate-dev-rules
score:
  band: strong
  composite: 64.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.53
      facet: regulatory
      mean: 15.1
      score: 32.0
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 58.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 64.44
  coverage:
    artifact_dirs: 45
    catalog_earned: 84.8
    catalog_earned_first_party: 24.0
    catalog_gap: 30.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 22.0
    contract_quality: 55.6
    developer_ergonomics: 52.8
    discoverability: 82.1
    operational_transparency: 52.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 64.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 15
    mcp: derived
    skills: unknown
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
    applies: true
    score: 38.9
screenshot: https://apis.io/screenshots/exchangerate-dev/exchangerate-dev-2026-11-03T131733.png
security:
- kind: authentication
  name: exchangerate-dev Authentication
  slug: exchangerate-dev-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: exchangerate-dev Domain Security
  slug: exchangerate-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: exchangerate-dev Vulnerability Disclosure
  slug: exchangerate-dev-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: exchangerate-dev-get-latest
  slug: exchangerate-dev-get-latest
  url: https://artifacts.apis.io/exchangerate-dev/skills/exchangerate-dev-get-latest.md
- name: exchangerate-dev-list-currencies
  slug: exchangerate-dev-list-currencies
  url: https://artifacts.apis.io/exchangerate-dev/skills/exchangerate-dev-list-currencies.md
slug: exchangerate-dev
tags:
- Company
- Finance
- Currency
- Exchange Rates
website: https://exchangerate.dev/
---
