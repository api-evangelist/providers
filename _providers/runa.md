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
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    pagination_ratio: false
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.0
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Runa Agentic Access
  operation_count: 10
  slug: runa-agentic-access
  summary_line: 10 operations · 1 acting
api_count: 1
apis:
- baseURL: https://api.runa.io/v2
  baseurl_source: declared
  description: Retrieve account balance by currency.
  name: Runa Balance API
  slug: runa-balance-api
- baseURL: https://api.runa.io/v2
  baseurl_source: declared
  description: Create, retrieve, list, and estimate digital reward orders.
  name: Runa Orders API
  slug: runa-orders-api
- baseURL: https://api.runa.io/v2
  baseurl_source: declared
  description: Browse the Runa product catalog by name, category, or country.
  name: Runa Products API
  slug: runa-products-api
- baseURL: https://api.runa.io/v2
  baseurl_source: declared
  description: Utility endpoints for connectivity testing.
  name: Runa Utilities API
  slug: runa-utilities-api
artifact_total: 27
collections:
- collection_type: postman
  name: Runa Payouts Balance API
  slug: postman-runa-balance-api
- collection_type: postman
  name: Runa Payouts Balance Orders API
  slug: postman-runa-orders-api
- collection_type: postman
  name: Runa Payouts Balance Products API
  slug: postman-runa-products-api
- collection_type: postman
  name: Runa Payouts Balance Utilities API
  slug: postman-runa-utilities-api
- collection_type: open
  name: Runa Payouts Balance API
  slug: open-runa-balance-api
- collection_type: open
  name: Runa Payouts Balance Orders API
  slug: open-runa-orders-api
- collection_type: open
  name: Runa Payouts API
  slug: open-runa-payouts-api
- collection_type: open
  name: Runa Payouts Balance Products API
  slug: open-runa-products-api
- collection_type: open
  name: Runa Payouts Balance Utilities API
  slug: open-runa-utilities-api
common:
- group: commercial
  href: https://artifacts.apis.io/runa/plans/runa-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/runa-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/runa/rate-limits/runa-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/runa-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/runa/finops/runa-finops.yml
  title: ''
  type: FinOps
  url: finops/runa-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.runa.io/
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/runa/overview
- group: agent
  href: https://artifacts.apis.io/runa/agentic-access/runa-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/runa-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/runa/security/runa-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/runa-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/runa/security/runa-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/runa-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/runa/authentication/runa-authentication.yml
  title: ''
  type: Authentication
  url: authentication/runa-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/runapayouts
- group: start
  title: ''
  type: Portal
  url: https://developer.runa.io/
- group: auth
  title: ''
  type: Authentication
  url: https://developer.runa.io/docs/getting-an-api-key
- group: start
  title: ''
  type: Signup
  url: https://app.runa.io/
- group: start
  title: ''
  type: Sandbox
  url: https://developer.runa.io/docs/playground
- group: commercial
  title: ''
  type: TermsOfService
  url: https://runa.io/legal/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://runa.io/privacy-policy/
- group: company
  title: ''
  type: Blog
  url: https://runa.io/blog/
- group: agent
  title: ''
  type: LlmsText
  url: https://developer.runa.io/llms.txt
created: '2025-02-08'
description: Runa is a global digital payouts platform that enables businesses to automate digital reward and gift card distribution through a single API. The platform provides access to over 5,000 gift cards and payout options across 190+ countries, supporting B2C payments, employee rewards, customer incentives, and loyalty programs. The Runa API supports synchronous and asynchronous order modes, balance management, product catalog browsing, and webhook-based event notifications for order completions.
examples:
- key_count: 2
  name: Runa Create Order Example
  slug: runa-create-order-example
- key_count: 2
  name: Runa Get Balance Example
  slug: runa-get-balance-example
finops:
- has_sources: false
  method: generated
  name: Runa Finops
  primary_unit: request
  service_category: API
  slug: runa-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/runa.png
json_schemas:
- name: Runa Order
  property_count: 6
  slug: runa-order
json_structures:
- name: Runa Structure
  property_count: 0
  slug: runa-structure
jsonld:
- class_count: 5
  name: Runa Context
  property_count: 14
  slug: runa-context
layout: provider
modified: '2026-05-19'
name: Runa
nav: Providers
network: true
overview: 'Runa publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Balance API, Orders API, Products API, and 1 more. Tagged areas include Gift Cards, Rewards, Payments, Incentives, and Payouts.


  The Runa catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Runa''s developer surface includes authentication, developer portal, signup flow, sandbox, engineering blog, and 13 more developer resources.'
plans:
- name: Runa Plans Pricing
  plan_count: 3
  slug: runa-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 5
  name: Runa Rate Limits
  slug: runa-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Runa — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: runa-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 59
  extends:
  - spectral:oas
  name: Runa API Rules
  rule_count: 18
  severity_counts:
    error: 2
    hint: 0
    info: 1
    warn: 15
  slug: runa-spectral-rules
score:
  band: thin
  composite: 38.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.78
      facet: regulatory
      mean: 19.5
      score: 14.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 40.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.56
  coverage:
    artifact_dirs: 21
    catalog_earned: 58.5
    catalog_earned_first_party: 0.0
    catalog_gap: 56.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 13.6
    contract_quality: 68.6
    developer_ergonomics: 41.7
    discoverability: 73.2
    operational_transparency: 7.1
  previous_composite: 38.6
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 14.3
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/runa/runa-2026-06-20T193249.png
security:
- kind: authentication
  name: Runa Authentication
  slug: runa-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Runa Domain Security
  slug: runa-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Runa Trust Center
  slug: runa-trust-center
  summary_line: ISO 27001, PCI DSS, GDPR
slug: runa
tags:
- Gift Cards
- Rewards
- Payments
- Incentives
- Payouts
- Loyalty & Incentives
website: https://www.runa.io/
---
