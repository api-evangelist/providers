---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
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
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 12.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.textanywhere.com
  baseurl_source: declared
  description: 'Clockwork SMS API as documented publicly: 76 operations. Contract generated from the documentation by API Evangelist (2026-11-15); not the provider''s own document.'
  name: Clockwork SMS API
  slug: clockwork-sms-api
artifact_total: 11
common:
- group: other
  href: https://artifacts.apis.io/clockwork-sms/capabilities/clockwork-sms-capability-edges.yml
  title: Clockwork SMS Business Capability Map
  type: CapabilityMap
  url: capabilities/clockwork-sms-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/clockwork-sms/plans/clockwork-sms-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/clockwork-sms-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/clockwork-sms/rules/clockwork-sms-rules.yml
  title: ''
  type: Spectral
  url: rules/clockwork-sms-rules.yml
- group: design
  href: https://artifacts.apis.io/clockwork-sms/json-ld/clockwork-sms-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/clockwork-sms-context.jsonld
- group: design
  href: https://artifacts.apis.io/clockwork-sms/vocabulary/clockwork-sms-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/clockwork-sms-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/clockwork-sms/data-model/clockwork-sms-data-model.yml
  title: ''
  type: DataModel
  url: data-model/clockwork-sms-data-model.yml
- group: design
  href: https://artifacts.apis.io/clockwork-sms/conformance/clockwork-sms-conformance.yml
  title: ''
  type: Conformance
  url: conformance/clockwork-sms-conformance.yml
- group: agent
  href: https://artifacts.apis.io/clockwork-sms/llms/clockwork-sms-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/clockwork-sms-llms.txt
- group: other
  href: https://artifacts.apis.io/clockwork-sms/hosts/clockwork-sms-hosts.yml
  title: ''
  type: Hosts
  url: hosts/clockwork-sms-hosts.yml
- group: other
  href: https://artifacts.apis.io/clockwork-sms/vendors/clockwork-sms-vendors.yml
  title: ''
  type: Vendors
  url: vendors/clockwork-sms-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://www.textanywhere.com/resources/blog/security/sms-security/
- group: start
  title: ''
  type: Login
  url: https://www.textanywhere.com/log-in/
- group: auth
  href: https://artifacts.apis.io/clockwork-sms/security/clockwork-sms-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/clockwork-sms-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.textanywhere.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.textanywhere.com/developer-zone/
- group: docs
  title: ''
  type: Documentation
  url: https://www.textanywhere.com/developer-zone/
- group: docs
  title: ''
  type: APIReference
  url: https://www.textanywhere.com/developer-zone/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.textanywhere.com/sign-up/
- group: operate
  title: ''
  type: Support
  url: https://www.textanywhere.com/contact-us/
- group: company
  title: ''
  type: Blog
  url: https://www.textanywhere.com/resources/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.textanywhere.com/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.textanywhere.com/policy-documents/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.textanywhere.com/policy-documents/privacy-policy/
coverage:
  checked: '2026-11-15'
  detail: Documentation pages are rendered via JavaScript and no machine‑readable OpenAPI spec is available.
  evidence:
  - status: 200
    url: https://developers.textanywhere.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-15'
description: Clockwork SMS, operating under the TextAnywhere brand, provides UK‑based SMS marketing and messaging services. It enables businesses of all sizes to send bulk SMS, alerts, and promotional messages, offering features such as a message template library, pricing plans starting at £54 per month, and integrations for email‑to‑SMS and virtual numbers. The platform serves over 35,000 customers, handling more than 3 billion messages annually, and focuses on improving customer engagement, experience, and retention.
image: https://ops.textanywhere.com/wp-content/uploads/ta-to-esx-free-trial-home-page.webp
json_schemas:
- name: PostApiV10RestContactRequest
  property_count: 12
  slug: clockwork-sms-post-api-v10-rest-contact-request
- name: PostApiV10RestParamsmsRequest
  property_count: 9
  slug: clockwork-sms-post-api-v10-rest-paramsms-request
- name: PostApiV10RestSmstogroupsRequest
  property_count: 7
  slug: clockwork-sms-post-api-v10-rest-smstogroups-request
- name: PostApiV10RestSubaccountRequest
  property_count: 23
  slug: clockwork-sms-post-api-v10-rest-subaccount-request
- name: PostApiV10RestSubaccountUserparamSubaccountPurchaseRequest
  property_count: 6
  slug: clockwork-sms-post-api-v10-rest-subaccount-userparam-subaccount-purchase-request
- name: PutApiV10RestSubaccountUserparamSubaccountIdRequest
  property_count: 23
  slug: clockwork-sms-put-api-v10-rest-subaccount-userparam-subaccount-id-request
jsonld:
- class_count: 34
  name: Clockwork Sms Context
  property_count: 64
  slug: clockwork-sms-context
layout: provider
modified: '2026-11-15'
name: Clockwork SMS
nav: Providers
network: true
overview: 'Clockwork SMS is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, SMS, Marketing, United Kingdom, and Communications.


  The Clockwork SMS catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Clockwork SMS''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, and 17 more developer resources.'
plans:
- name: Clockwork SMS Plans Pricing
  plan_count: 3
  slug: clockwork-sms-plans-pricing
random_paper: 39
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: Clockwork SMS API Rules
  rule_count: 43
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 1
  slug: clockwork-sms-rules
score:
  band: thin
  composite: 38.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 20.4
      score: 16.0
      weight: 0.15
    base: 39.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.38
  coverage:
    artifact_dirs: 19
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 22.0
    contract_quality: 30.1
    developer_ergonomics: 44.2
    discoverability: 73.2
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 38.4
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 16.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Clockwork SMS Domain Security
  slug: clockwork-sms-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: clockwork-sms
tags:
- Company
- SMS
- Marketing
- United Kingdom
- Communications
website: https://www.textanywhere.com/
---
