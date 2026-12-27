---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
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
    dynamic_client_registration: true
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
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: Budbee Agentic Access
  operation_count: 23
  slug: budbee-agentic-access
  summary_line: 23 operations · 8 acting
api_count: 9
apis:
- baseURL: https://api.budbee.com
  baseurl_source: declared
  description: The Box API from Budbee — 1 operation(s) for box.
  name: Budbee Box API
  slug: budbee-box-api
- baseURL: https://api.budbee.com
  baseurl_source: declared
  description: The Boxes API from Budbee — 3 operation(s) for boxes.
  name: Budbee Boxes API
  slug: budbee-boxes-api
- baseURL: https://api.budbee.com
  baseurl_source: declared
  description: The Budbee API API from Budbee — 1 operation(s) for budbee api.
  name: Budbee Budbee API
  slug: budbee-budbee-api-api
- baseURL: https://api.budbee.com
  baseurl_source: declared
  description: The Intervals API from Budbee — 1 operation(s) for intervals.
  name: Budbee Intervals API
  slug: budbee-intervals-api
- baseURL: https://api.budbee.com
  baseurl_source: declared
  description: The Multiple API from Budbee — 7 operation(s) for multiple.
  name: Budbee Multiple API
  slug: budbee-multiple-api
- baseURL: https://api.budbee.com
  baseurl_source: declared
  description: The Postalcodes API from Budbee — 2 operation(s) for postalcodes.
  name: Budbee Postalcodes API
  slug: budbee-postalcodes-api
- baseURL: https://api.budbee.com
  baseurl_source: declared
  description: The Returns API from Budbee — 1 operation(s) for returns.
  name: Budbee Returns API
  slug: budbee-returns-api
- baseURL: https://api.budbee.com
  baseurl_source: declared
  description: The Users API from Budbee — 1 operation(s) for users.
  name: Budbee Users API
  slug: budbee-users-api
- baseURL: https://api.budbee.com
  baseurl_source: declared
  description: The Webhooks API from Budbee — 1 operation(s) for webhooks.
  name: Budbee Webhooks API
  slug: budbee-webhooks-api
artifact_total: 27
common:
- group: agent
  href: https://artifacts.apis.io/budbee/agentic-access/budbee-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/budbee-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/budbee/well-known/budbee-clarity-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/budbee-clarity-security.txt
- group: agent
  href: https://artifacts.apis.io/budbee/well-known/budbee-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/budbee-well-known.yml
- group: design
  href: https://artifacts.apis.io/budbee/rules/budbee-rules.yml
  title: ''
  type: Spectral
  url: rules/budbee-rules.yml
- group: design
  href: https://artifacts.apis.io/budbee/json-ld/budbee-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/budbee-context.jsonld
- group: design
  href: https://artifacts.apis.io/budbee/vocabulary/budbee-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/budbee-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/budbee/data-model/budbee-data-model.yml
  title: ''
  type: DataModel
  url: data-model/budbee-data-model.yml
- group: auth
  title: ''
  type: Security
  url: https://clarity.com/vdp
- group: design
  href: https://artifacts.apis.io/budbee/conformance/budbee-conformance.yml
  title: ''
  type: Conformance
  url: conformance/budbee-conformance.yml
- group: other
  href: https://artifacts.apis.io/budbee/hosts/budbee-hosts.yml
  title: ''
  type: Hosts
  url: hosts/budbee-hosts.yml
- group: other
  href: https://artifacts.apis.io/budbee/vendors/budbee-vendors.yml
  title: ''
  type: Vendors
  url: vendors/budbee-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://budbee.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://budbee.com/se/press/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.budbee.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.staging.budbee.com/
- group: auth
  href: https://artifacts.apis.io/budbee/security/budbee-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/budbee-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/budbee/security/budbee-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/budbee-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://budbee.com
coverage:
  checked: '2026-10-06'
  detail: Developer portal pages render via JavaScript, preventing machine-readable spec discovery.
  evidence:
  - status: 200
    url: https://developer.budbee.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-06'
description: Budbee provides a flexible, last‑mile delivery service across Europe, offering home delivery and returns with convenient time‑slot booking via its app or website. Founded in Sweden, Budbee focuses on sustainable logistics, using renewable diesel and optimizing routes to reduce emissions. It serves merchants and consumers, enabling easy parcel tracking, flexible Box locations for pick‑up and drop‑off, and integrates with e‑commerce platforms. Budbee aims to enhance the online shopping experience by ensuring reliable, environmentally‑friendly deliveries and returns.
image: https://budbee.com/wp-content/uploads/2022/06/adobestock452382338-min.jpeg
json_schemas:
- name: GetBoxesAllSeResponse
  property_count: 5
  slug: budbee-get-boxes-all-se-response
- name: GetBoxesBox0001Response
  property_count: 5
  slug: budbee-get-boxes-box0001-response
- name: GetIntervalsCountrycodePostalcodeFromdateTodateResponse
  property_count: 4
  slug: budbee-get-intervals-countrycode-postalcode-fromdate-todate-response
- name: GetPostalcodesCountrycodeResponse
  property_count: 1
  slug: budbee-get-postalcodes-countrycode-response
- name: GetPostalcodesValidateCountrycodePostalcodeResponse
  property_count: 9
  slug: budbee-get-postalcodes-validate-countrycode-postalcode-response
- name: GetResponse
  property_count: 8
  slug: budbee-get-response
- name: GetUsersCollectionPointsResponse
  property_count: 8
  slug: budbee-get-users-collection-points-response
- name: PostBoxReturnRequest
  property_count: 5
  slug: budbee-post-box-return-request
- name: PostBoxReturnResponse
  property_count: 5
  slug: budbee-post-box-return-response
- name: PostMultipleOrdersRequest
  property_count: 5
  slug: budbee-post-multiple-orders-request
- name: PostReturnsRequest
  property_count: 4
  slug: budbee-post-returns-request
- name: PostReturnsResponse
  property_count: 4
  slug: budbee-post-returns-response
- name: PostWebhooksWebhookidRequest
  property_count: 1
  slug: budbee-post-webhooks-webhookid-request
jsonld:
- class_count: 21
  name: Budbee Context
  property_count: 42
  slug: budbee-context
layout: provider
modified: '2026-10-06'
name: Budbee
nav: Providers
network: true
overview: 'Budbee is listed with 9 APIs on the [APIs.io](https://apis.io/) network, including Box API, Boxes API, Budbee API, and 6 more. Tagged areas include Company, Delivery, Logistics, E-Commerce, and Sustainability.


  The Budbee catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Budbee''s developer surface includes documentation and 17 more developer resources.'
random_paper: 15
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: Budbee API Rules
  rule_count: 43
  severity_counts:
    error: 38
    hint: 0
    info: 3
    warn: 2
  slug: budbee-rules
score:
  band: emerging
  composite: 25.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.99
      facet: regulatory
      mean: 15.1
      score: 21.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 24.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.97
  coverage:
    artifact_dirs: 20
    catalog_earned: 65.8
    catalog_earned_first_party: 0.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 31.7
    developer_ergonomics: 14.0
    discoverability: 83.9
    operational_transparency: 9.5
  previous_composite: 25.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 10
      marker_coverage: 100.0
      total: 10
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/budbee/budbee-2026-11-03T122732.png
security:
- kind: domain-security
  name: Budbee Domain Security
  slug: budbee-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Budbee Vulnerability Disclosure
  slug: budbee-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: budbee
tags:
- Company
- Delivery
- Logistics
- E-Commerce
- Sustainability
website: https://budbee.com
---
