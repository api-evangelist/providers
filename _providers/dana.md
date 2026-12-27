---
access_model:
  confidence: high
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  - scopes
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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Dana Agentic Access
  operation_count: 7
  slug: dana-agentic-access
  summary_line: 7 operations · 1 acting
api_count: 1
apis:
- baseURL: https://api.danaaftermarket.com
  baseurl_source: declared
  description: Check inventory availability.
  name: Dana Availability API
  slug: dana-availability-api
- baseURL: https://api.danaaftermarket.com
  baseurl_source: declared
  description: Place and manage orders.
  name: Dana Orders API
  slug: dana-orders-api
- baseURL: https://api.danaaftermarket.com
  baseurl_source: declared
  description: Search and retrieve part information.
  name: Dana Parts API
  slug: dana-parts-api
- baseURL: https://api.danaaftermarket.com
  baseurl_source: declared
  description: Retrieve pricing information.
  name: Dana Pricing API
  slug: dana-pricing-api
- baseURL: https://api.danaaftermarket.com
  baseurl_source: declared
  description: Track shipments and delivery status.
  name: Dana Shipping API
  slug: dana-shipping-api
artifact_total: 23
collections:
- collection_type: open
  name: Dana Aftermarket API
  slug: open-dana-aftermarket-api
- collection_type: open
  name: Dana Aftermarket Availability API
  slug: open-dana-availability-api
- collection_type: open
  name: Dana Aftermarket Availability Orders API
  slug: open-dana-orders-api
- collection_type: open
  name: Dana Aftermarket Availability Parts API
  slug: open-dana-parts-api
- collection_type: open
  name: Dana Aftermarket Availability Pricing API
  slug: open-dana-pricing-api
- collection_type: open
  name: Dana Aftermarket Availability Shipping API
  slug: open-dana-shipping-api
common:
- group: commercial
  href: https://artifacts.apis.io/dana/plans/dana-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dana-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/dana/rate-limits/dana-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/dana-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/dana/finops/dana-finops.yml
  title: ''
  type: FinOps
  url: finops/dana-finops.yml
- group: agent
  href: https://artifacts.apis.io/dana/well-known/dana-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/dana-well-known.yml
- group: auth
  href: https://artifacts.apis.io/dana/scopes/dana-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/dana-scopes.yml
- group: other
  title: ''
  type: OpenIDConnect
  url: https://www.dana.com/.well-known/openid-configuration
- group: design
  href: https://artifacts.apis.io/dana/conformance/dana-conformance.yml
  title: ''
  type: Conformance
  url: conformance/dana-conformance.yml
- group: auth
  href: https://artifacts.apis.io/dana/conformance/dana-conformance.yml
  title: ''
  type: Compliance
  url: conformance/dana-conformance.yml
- group: design
  href: https://artifacts.apis.io/dana/lifecycle/dana-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/dana-lifecycle.yml
- group: build
  href: https://artifacts.apis.io/dana/packages/dana-packages.yml
  title: ''
  type: Packages
  url: packages/dana-packages.yml
- group: agent
  href: https://artifacts.apis.io/dana/llms/dana-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dana-llms.txt
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.dana.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.dana.com/privacy-notice/
- group: operate
  title: ''
  type: Support
  url: https://www.dana.com/contact/
- group: start
  title: ''
  type: SignUp
  url: https://www.danaaftermarket.com/MyAccount/CreateAccount
- group: start
  title: ''
  type: Login
  url: https://www.danaaftermarket.com/SignIn
- group: company
  title: ''
  type: Investor Relations
  url: https://www.dana.com/investors/
- group: company
  title: ''
  type: Newsroom
  url: https://www.dana.com/newsroom/
- group: other
  title: ''
  type: Alias
  url: https://raw.githubusercontent.com/api-evangelist/dana/refs/heads/main/apis.yml
- group: agent
  href: https://artifacts.apis.io/dana/agentic-access/dana-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/dana-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/dana/security/dana-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dana-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/dana/authentication/dana-authentication.yml
  title: ''
  type: Authentication
  url: authentication/dana-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/dana-incorporated
- group: company
  title: ''
  type: Website
  url: https://www.dana.com/
- group: start
  title: ''
  type: Portal
  url: https://developer.danaaftermarket.com/
- group: design
  href: https://artifacts.apis.io/dana/json-ld/dana-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/dana-context.jsonld
- group: design
  href: https://artifacts.apis.io/dana/vocabulary/dana-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/dana-vocabulary.yml
- group: commercial
  href: https://artifacts.apis.io/dana/terms/dana-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/dana-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/dana/privacy/dana-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/dana-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/dana/eligibility/dana-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/dana-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/dana/data-license/dana-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/dana-data-license.yml
created: '2026-03-21'
description: Dana Incorporated is a global supplier of fully integrated drivetrain and electrified propulsion systems for passenger vehicles, commercial trucks, and off-highway equipment. Dana operates a developer portal at developer.danaaftermarket.com offering eight APIs for aftermarket parts search, availability, pricing, ordering, and shipment tracking across its global distribution network.
finops:
- has_sources: true
  method: generated
  name: Dana Finops
  primary_unit: ''
  service_category: Automotive Aftermarket
  slug: dana-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/dana.png
json_schemas:
- name: Order
  property_count: 5
  slug: order
- name: Part
  property_count: 9
  slug: part
jsonld:
- class_count: 2
  name: Dana Context
  property_count: 13
  slug: dana-context
layout: provider
modified: '2026-05-19'
name: Dana
nav: Providers
network: true
overview: 'Dana publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Availability API, Orders API, Parts API, and 2 more. Tagged areas include Aftermarket, Auto Parts, Drivetrain, E-Commerce, and Supply Chain.


  The Dana catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Dana''s developer surface includes support, signup flow, authentication, developer portal, and 27 more developer resources.'
plans:
- name: Dana Plans Pricing
  plan_count: 1
  slug: dana-plans-pricing
press:
- date: ''
  title: Dana named inaugural winner of the EY/Microsoft Digital ...
  url: https://www.prnewswire.com/news-releases/dana-named-inaugural-winner-of-the-eymicrosoft-digital-innovation-award-300251296.html
- date: ''
  title: Dana Holding Corp. 'BB' Corporate Credit Rating A
  url: https://www.spglobal.com/ratings/en/regulatory/article/-/view/type/HTML/id/1170016
- date: ''
  title: 'Dana Holding Corporation: Optimizing Products and Processes ...'
  url: https://www.hpcwire.com/aiwire/2011/06/09/dana_holding_corporation_optimizing_products_and_processes_with_hpc/
- date: ''
  title: Dana Holding Corporation News and Press Releases
  url: https://www.prnewswire.com/news/dana-holding-corporation/?page=2
- date: ''
  title: Dana and Chrysler relations fester as costs rise
  url: https://www.autonews.com/article/20080807/OEM02/308079998/dana-and-chrysler-relations-fester-as-costs-rise/
random_paper: 4
rate_limits:
- limit_count: 1
  name: Dana Rate Limits
  slug: dana-rate-limits
rules:
- authorship: unmarked
  effective_rule_count: 46
  extends:
  - spectral:oas
  name: Dana — aftermarket api rules
  rule_count: 5
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 4
  slug: dana-aftermarket-api-rules
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Dana — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: dana-jsonschema-spectral-rules
scopes:
- name: Dana Scopes
  scope_count: 8
  slug: dana-scopes
  summary_line: 8 scopes
score:
  band: developing
  composite: 44.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.57
      facet: regulatory
      mean: 15.1
      score: 32.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 42.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.52
  coverage:
    artifact_dirs: 33
    catalog_earned: 67.0
    catalog_earned_first_party: 0.0
    catalog_gap: 48.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 45.5
    contract_quality: 59.9
    developer_ergonomics: 27.9
    discoverability: 75.0
    operational_transparency: 4.8
  previous_composite: 44.5
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 5
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/dana/dana-2026-06-20T175459.png
security:
- kind: authentication
  name: Dana Authentication
  slug: dana-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Dana Domain Security
  slug: dana-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: dana
tags:
- Aftermarket
- Auto Parts
- Drivetrain
- E-Commerce
- Supply Chain
- Fortune 500
website: https://www.dana.com/
---
