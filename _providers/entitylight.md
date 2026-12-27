---
access_model:
  confidence: medium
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
  - security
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
    cli: false
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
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
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 1
  name: Entitylight Agentic Access
  operation_count: 20
  slug: entitylight-agentic-access
  summary_line: 20 operations · 10 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.entitylight.com/v1
  baseurl_source: declared
  description: The Business Searches API from Entitylight — 2 operation(s) for business searches.
  name: Entitylight Business Searches API
  phrasing_intents:
  - id: postBusinessSearches
    intent: Find businesses by officer, agent or address
    question: Which businesses list a given officer or registered agent?
  - id: getBusinessSearchesByBusinessSearchId
    intent: Get a business search result
    question: What did a business search find?
  phrasing_ops: 2
  slug: entitylight-business-searches-api
- baseURL: https://api.entitylight.com/v1
  baseurl_source: declared
  description: The Lookups API from Entitylight — 4 operation(s) for lookups.
  name: Entitylight Lookups API
  phrasing_intents:
  - id: getLookups
    intent: List my business lookups
    question: Which business lookups have I started?
  - id: postLookups
    intent: Look up a business's records
    question: How do I look up a company's Secretary of State record and UCC filings?
  - id: getLookupsByLookupId
    intent: Get a business lookup
    question: What did a particular lookup find?
  - id: postLookupsByLookupIdPick
    intent: Pick the business to continue a failed lookup
    question: How do I resolve an ambiguous business name in a failed lookup?
  - id: getLookupsByLookupIdScreenshot
    intent: Get the state page screenshot
    question: Can I see the state's page for a business as it looked when the lookup ran?
  phrasing_ops: 5
  slug: entitylight-lookups-api
- baseURL: https://api.entitylight.com/v1
  baseurl_source: declared
  description: The Ofac Screenings API from Entitylight — 2 operation(s) for ofac screenings.
  name: Entitylight Ofac Screenings API
  phrasing_intents:
  - id: postOfacScreenings
    intent: Screen a name against sanctions and PEP lists
    question: Is this company on any sanctions or debarment lists?
  - id: getOfacScreeningsByOfacScreeningId
    intent: Get an OFAC screening result
    question: What did a previous OFAC screening find?
  phrasing_ops: 2
  slug: entitylight-ofac-screenings-api
- baseURL: https://api.entitylight.com/v1
  baseurl_source: declared
  description: The Ucc Searches API from Entitylight — 2 operation(s) for ucc searches.
  name: Entitylight Ucc Searches API
  phrasing_intents:
  - id: postUccSearches
    intent: Search UCC filings by debtor name
    question: How do I find UCC liens filed against a company by its legal name?
  - id: getUccSearchesByUccSearchId
    intent: Get a UCC search result
    question: What liens were found in a UCC search I ran?
  phrasing_ops: 2
  slug: entitylight-ucc-searches-api
- baseURL: https://api.entitylight.com/v1
  baseurl_source: declared
  description: The Usage API from Entitylight — 1 operation(s) for usage.
  name: Entitylight Usage API
  phrasing_intents:
  - id: getUsage
    intent: Read plan usage
    question: How many lookups have I used on my plan?
  phrasing_ops: 1
  slug: entitylight-usage-api
- baseURL: https://api.entitylight.com/v1
  baseurl_source: declared
  description: The Watches API from Entitylight — 2 operation(s) for watches.
  name: Entitylight Watches API
  phrasing_intents:
  - id: getWatches
    intent: List watched businesses
    question: Which businesses am I watching for new filings and lawsuits?
  - id: postWatches
    intent: Watch a business for filings and lawsuits
    question: How do I get alerts when a company I'm watching gets a new lawsuit or UCC filing?
  - id: patchWatchesByWatchId
    intent: Change how often or when a watch runs
    question: Can I make a watched business checked more or less often?
  - id: deleteWatchesByWatchId
    intent: Stop watching a business
    question: How do I stop watching a company so I stop getting alerts?
  phrasing_ops: 4
  slug: entitylight-watches-api
- baseURL: https://api.entitylight.com/v1
  baseurl_source: declared
  description: The Webhook API from Entitylight — 2 operation(s) for webhook.
  name: Entitylight Webhook API
  phrasing_intents:
  - id: getWebhook
    intent: Read the webhook URL
    question: Where is the webhook URL I set for Entitylight?
  - id: putWebhook
    intent: Set the webhook URL
    question: How do I point Entitylight at my own HTTPS URL for filings and lawsuits?
  - id: deleteWebhook
    intent: Remove the webhook URL
    question: How do I stop Entitylight from sending webhooks to my URL?
  - id: postWebhookTest
    intent: Send a test webhook event
    question: Can I trigger a test event to my webhook URL?
  phrasing_ops: 4
  slug: entitylight-webhook-api
artifact_total: 24
asyncapis:
- description: ''
  name: Entitylight Webhooks
  slug: entitylight-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/entitylight/agentic-access/entitylight-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/entitylight-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/entitylight/plans/entitylight-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/entitylight-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/entitylight/rules/entitylight-rules.yml
  title: ''
  type: Spectral
  url: rules/entitylight-rules.yml
- group: design
  href: https://artifacts.apis.io/entitylight/json-ld/entitylight-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/entitylight-context.jsonld
- group: design
  href: https://artifacts.apis.io/entitylight/vocabulary/entitylight-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/entitylight-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/entitylight/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/entitylight/asyncapi/entitylight-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/entitylight-webhooks.yml
- group: design
  href: https://artifacts.apis.io/entitylight/data-model/entitylight-data-model.yml
  title: ''
  type: DataModel
  url: data-model/entitylight-data-model.yml
- group: auth
  href: https://artifacts.apis.io/entitylight/authentication/entitylight-authentication.yml
  title: ''
  type: Authentication
  url: authentication/entitylight-authentication.yml
- group: design
  href: https://artifacts.apis.io/entitylight/errors/entitylight-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/entitylight-problem-types.yml
- group: design
  href: https://artifacts.apis.io/entitylight/conformance/entitylight-conformance.yml
  title: ''
  type: Conformance
  url: conformance/entitylight-conformance.yml
- group: agent
  href: https://artifacts.apis.io/entitylight/llms/entitylight-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/entitylight-llms.txt
- group: other
  href: https://artifacts.apis.io/entitylight/hosts/entitylight-hosts.yml
  title: ''
  type: Hosts
  url: hosts/entitylight-hosts.yml
- group: other
  href: https://artifacts.apis.io/entitylight/vendors/entitylight-vendors.yml
  title: ''
  type: Vendors
  url: vendors/entitylight-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://entitylight.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://entitylight.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://entitylight.com/pricing
- group: start
  title: ''
  type: Login
  url: https://entitylight.com/sign-in
- group: auth
  href: https://artifacts.apis.io/entitylight/security/entitylight-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/entitylight-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://entitylight.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://entitylight.com/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://entitylight.com/docs
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/entitylight
- group: commercial
  href: https://artifacts.apis.io/entitylight/terms/entitylight-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/entitylight-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/entitylight/privacy/entitylight-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/entitylight-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/entitylight/eligibility/entitylight-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/entitylight-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/entitylight/ai-preferences/entitylight-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/entitylight-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/entitylight/data-license/entitylight-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/entitylight-data-license.yml
created: '2026-10-30'
description: Entitylight provides a unified API for accessing Secretary of State records, UCC filings, and court case data, enabling lenders and businesses to perform comprehensive business verification, lien searches, and lawsuit monitoring. The platform offers real-time alerts for new liens and lawsuits, detailed reporting, and a pricing model for scalable usage.
finops:
- has_sources: true
  method: derived
  name: Entitylight Finops
  primary_unit: ''
  service_category: ''
  slug: entitylight-finops
  template: true
image: https://entitylight.com/opengraph-image
json_schemas:
- name: BusinessSearch
  property_count: 10
  slug: entitylight-business-search
- name: Lookup
  property_count: 19
  slug: entitylight-lookup
- name: OfacScreening
  property_count: 11
  slug: entitylight-ofac-screening
- name: UccSearch
  property_count: 11
  slug: entitylight-ucc-search
- name: Usage
  property_count: 7
  slug: entitylight-usage
- name: Watch
  property_count: 12
  slug: entitylight-watch
- name: WebhookRequest
  property_count: 2
  slug: entitylight-webhook-request
- name: WebhookSettings
  property_count: 2
  slug: entitylight-webhook-settings
jsonld:
- class_count: 17
  name: Entitylight Context
  property_count: 61
  slug: entitylight-context
layout: provider
modified: '2026-10-30'
name: Entitylight
nav: Providers
network: true
overview: 'Entitylight publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Business Searches API, Lookups API, Ofac Screenings API, and 4 more. Tagged areas include Company, Business, UCC, Litigation, and Monitoring.


  The Entitylight catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Entitylight''s developer surface includes authentication, pricing, getting-started guide, and 25 more developer resources.'
plans:
- name: Entitylight Plans Pricing
  plan_count: 4
  slug: entitylight-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 0
  name: Entitylight Rate Limits
  slug: entitylight-rate-limits
rules:
- authorship: generated
  effective_rule_count: 54
  extends:
  - spectral:oas
  name: Entitylight API Rules
  rule_count: 13
  severity_counts:
    error: 11
    hint: 0
    info: 1
    warn: 1
  slug: entitylight-rules
score:
  band: developing
  composite: 51.7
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
    base: 51.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.7
  coverage:
    artifact_dirs: 42
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 22.0
    contract_quality: 69.7
    developer_ergonomics: 41.2
    discoverability: 73.2
    operational_transparency: 7.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 51.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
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
screenshot: https://apis.io/screenshots/entitylight/entitylight-2026-11-03T131534.png
security:
- kind: authentication
  name: Entitylight Authentication
  slug: entitylight-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Entitylight Domain Security
  slug: entitylight-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: entitylight
tags:
- Company
- Business
- UCC
- Litigation
- Monitoring
website: https://entitylight.com
---
