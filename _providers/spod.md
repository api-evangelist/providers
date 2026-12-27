---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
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
    error_semantics: derived
    event_surface_described: false
    idempotency: false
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 12
  human_in_the_loop: 0
  name: SPOD Agentic Access
  operation_count: 23
  slug: spod-agentic-access
  summary_line: 23 operations · 12 acting
api_count: 2
apis:
- baseURL: https://rest.spod.com
  baseurl_source: declared
  description: The Articles API from SPOD — 2 operation(s) for articles.
  name: SPOD Articles API
  slug: spod-articles-api
- baseURL: https://rest.spod.com
  baseurl_source: declared
  description: The Common API from SPOD — 1 operation(s) for common.
  name: SPOD Common API
  slug: spod-common-api
- baseURL: https://rest.spod.com
  baseurl_source: declared
  description: The Orders API from SPOD — 4 operation(s) for orders.
  name: SPOD Orders API
  slug: spod-orders-api
- baseURL: https://rest.spod.com
  baseurl_source: declared
  description: The Product Types API from SPOD — 2 operation(s) for product types.
  name: SPOD Product Types API
  slug: spod-product-types-api
- baseURL: https://rest.spod.com
  baseurl_source: declared
  description: The Shipping API from SPOD — 3 operation(s) for shipping.
  name: SPOD Shipping API
  slug: spod-shipping-api
- baseURL: https://rest.spod.com
  baseurl_source: declared
  description: The Stock API from SPOD — 2 operation(s) for stock.
  name: SPOD Stock API
  slug: spod-stock-api
- baseURL: https://rest.spod.com
  baseurl_source: declared
  description: The Subscriptions API from SPOD — 5 operation(s) for subscriptions.
  name: SPOD Subscriptions API
  slug: spod-subscriptions-api
- baseURL: https://rest.spod.com
  baseurl_source: declared
  description: Get the available stock on the variants of the created articles.
  name: SPOD Stocks API
  slug: spod-stocks-api
artifact_total: 31
collections:
- collection_type: open
  name: SPOD (Spreadconnect) Fulfillment REST Articles API
  slug: open-spod-articles-api
- collection_type: open
  name: SPOD (Spreadconnect) Fulfillment REST Articles Common API
  slug: open-spod-common-api
- collection_type: open
  name: SPOD (Spreadconnect) Fulfillment REST Articles Orders API
  slug: open-spod-orders-api
- collection_type: open
  name: SPOD (Spreadconnect) Fulfillment REST Articles Product Types API
  slug: open-spod-product-types-api
- collection_type: open
  name: SPOD (Spreadconnect) Fulfillment REST Articles Shipping API
  slug: open-spod-shipping-api
- collection_type: open
  name: SPOD (Spreadconnect) Fulfillment REST Articles Stock API
  slug: open-spod-stock-api
- collection_type: open
  name: SPOD (Spreadconnect) Fulfillment REST Articles Subscriptions API
  slug: open-spod-subscriptions-api
- collection_type: open
  name: SPOD (Spreadconnect) Fulfillment REST API
  slug: open-spod
common:
- group: agent
  href: https://artifacts.apis.io/spod/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/spod/well-known/spod-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/spod-www-security.txt
- group: design
  href: https://artifacts.apis.io/spod/rules/spod-rules.yml
  title: ''
  type: Spectral
  url: rules/spod-rules.yml
- group: design
  href: https://artifacts.apis.io/spod/json-ld/spod-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/spod-context.jsonld
- group: design
  href: https://artifacts.apis.io/spod/vocabulary/spod-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/spod-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/spod/data-model/spod-data-model.yml
  title: ''
  type: DataModel
  url: data-model/spod-data-model.yml
- group: auth
  href: https://artifacts.apis.io/spod/security/spod-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/spod-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/spod/errors/spod-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/spod-problem-types.yml
- group: design
  href: https://artifacts.apis.io/spod/conformance/spod-conformance.yml
  title: ''
  type: Conformance
  url: conformance/spod-conformance.yml
- group: agent
  href: https://artifacts.apis.io/spod/llms/spod-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/spod-llms.txt
- group: auth
  href: https://artifacts.apis.io/spod/well-known/spod-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/spod-security.txt
- group: agent
  href: https://artifacts.apis.io/spod/well-known/spod-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/spod-well-known.yml
- group: other
  href: https://artifacts.apis.io/spod/hosts/spod-hosts.yml
  title: ''
  type: Hosts
  url: hosts/spod-hosts.yml
- group: other
  href: https://artifacts.apis.io/spod/vendors/spod-vendors.yml
  title: ''
  type: Vendors
  url: vendors/spod-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.spreadshop.com/privacy-policy/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.spreadshop.com/helpcenter/getting-started/
- group: other
  href: https://artifacts.apis.io/spod/capabilities/spod-capability-edges.yml
  title: SPOD Business Capability Map
  type: CapabilityMap
  url: capabilities/spod-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/spod/agentic-access/spod-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/spod-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/spod/security/spod-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/spod-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/spod/security/spod-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/spod-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/spod/authentication/spod-authentication.yml
  title: ''
  type: Authentication
  url: authentication/spod-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/SP0D
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/spod-spreadshirt-print-on-demand
- group: company
  title: ''
  type: Website
  url: https://www.spreadshop.com/spreadconnect/
- group: docs
  title: ''
  type: Documentation
  url: https://rest.spod.com/docs/
- group: commercial
  href: https://artifacts.apis.io/spod/plans/spod-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/spod-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/spod/rate-limits/spod-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/spod-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/spod/finops/spod-finops.yml
  title: ''
  type: FinOps
  url: finops/spod-finops.yml
coverage:
  checked: '2026-12-11'
  detail: 'Identity guard (roadmap#1203): the record names SPOD, but the body the pass wrote describes a different business -- the recorded name ''SPOD'' was replaced with ''Spreadconnect'', which shares nothing with it; the Website spreadshop.com resembles neither the slug ''spod'' nor the name ''SPOD'''
  evidence:
  - status: 200
    url: https://www.spreadshop.com/spreadconnect/
  reason: domain-reassigned
  state: none
created: '2026-07-11'
description: SPOD (Spreadshirt Print-On-Demand), now branded Spreadconnect, is the print-on-demand and dropshipping fulfillment service from Spreadshirt. Its REST API (base https://rest.spod.com) lets any shop system create customizable articles from designs, place and manage orders, choose shipping types and track shipments, browse the catalog of 250+ product types, check stock, and subscribe to webhook notifications for article, order, and shipment events. Authentication is a per-account API access token sent in the X-SPOD-ACCESS-TOKEN header. There are no setup or monthly fees; sellers are invoiced per fulfilled order (base product price plus print and shipping costs).
finops:
- has_sources: true
  method: generated
  name: SPOD Finops
  primary_unit: ''
  service_category: Print on Demand and Fulfillment
  slug: spod-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/spod.png
json_schemas:
- name: ArticleRequest
  property_count: 4
  slug: spod-article-request
- name: OrderRequest
  property_count: 4
  slug: spod-order-request
- name: SubscriptionRequest
  property_count: 3
  slug: spod-subscription-request
jsonld:
- class_count: 3
  name: Spod Context
  property_count: 11
  slug: spod-context
layout: provider
modified: '2026-07-11'
name: SPOD
nav: Providers
network: true
overview: 'SPOD publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Articles API, Common API, Orders API, and 5 more. Tagged areas include Print on Demand, Dropshipping, Fulfillment, E-Commerce, and Merchandise.


  The SPOD catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  SPOD''s developer surface includes getting-started guide, authentication, documentation, and 25 more developer resources.'
plans:
- name: SPOD Plans Pricing
  plan_count: 1
  slug: spod-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 2
  name: SPOD Rate Limits
  slug: spod-rate-limits
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: SPOD API Rules
  rule_count: 63
  severity_counts:
    error: 51
    hint: 0
    info: 4
    warn: 8
  slug: spod-rules
score:
  band: developing
  composite: 41.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.11
      facet: regulatory
      mean: 15.1
      score: 29.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 40.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.47
  coverage:
    artifact_dirs: 29
    catalog_earned: 60.2
    catalog_earned_first_party: 0.0
    catalog_gap: 54.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 22.0
    contract_quality: 62.1
    developer_ergonomics: 42.4
    discoverability: 83.9
    operational_transparency: 19.0
  previous_composite: 41.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/spod/spod-2026-09-02T160535.png
security:
- kind: authentication
  name: SPOD Authentication
  slug: spod-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: SPOD Domain Security
  slug: spod-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: SPOD Vulnerability Disclosure
  slug: spod-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: spod-create-and-retrieve-article
  slug: spod-create-and-retrieve-article
  url: https://artifacts.apis.io/spod/skills/spod-create-and-retrieve-article.md
- name: spod-manage-subscriptions
  slug: spod-manage-subscriptions
  url: https://artifacts.apis.io/spod/skills/spod-manage-subscriptions.md
- name: spod-set-shipping
  slug: spod-set-shipping
  url: https://artifacts.apis.io/spod/skills/spod-set-shipping.md
slug: spod
tags:
- Print on Demand
- Dropshipping
- Fulfillment
- E-Commerce
- Merchandise
- Spreadshirt
- Spreadconnect
website: https://www.spreadshop.com/spreadconnect/
---
