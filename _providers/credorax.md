---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: true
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 23.3
  scored_at: '2026-12-26'
api_count: 5
apis:
- baseURL: https://api.shift4.com
  baseurl_source: declared
  description: The Charges API from Credorax — 1 operation(s) for charges.
  name: Credorax Charges API
  slug: credorax-charges-api
- baseURL: https://api.shift4.com
  baseurl_source: declared
  description: The Customers API from Credorax — 1 operation(s) for customers.
  name: Credorax Customers API
  slug: credorax-customers-api
- baseURL: https://api.shift4.com
  baseurl_source: declared
  description: The Events API from Credorax — 1 operation(s) for events.
  name: Credorax Events API
  slug: credorax-events-api
- baseURL: https://api.shift4.com
  baseurl_source: declared
  description: The Plans API from Credorax — 1 operation(s) for plans.
  name: Credorax Plans API
  slug: credorax-plans-api
- baseURL: https://api.shift4.com
  baseurl_source: declared
  description: The Tokens API from Credorax — 1 operation(s) for tokens.
  name: Credorax Tokens API
  slug: credorax-tokens-api
artifact_total: 15
common:
- group: design
  href: https://artifacts.apis.io/credorax/rules/credorax-rules.yml
  title: ''
  type: Spectral
  url: rules/credorax-rules.yml
- group: design
  href: https://artifacts.apis.io/credorax/json-ld/credorax-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/credorax-context.jsonld
- group: design
  href: https://artifacts.apis.io/credorax/vocabulary/credorax-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/credorax-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/credorax/data-model/credorax-data-model.yml
  title: ''
  type: DataModel
  url: data-model/credorax-data-model.yml
- group: operate
  href: https://artifacts.apis.io/credorax/changelog/credorax-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/credorax-changelog.yml
- group: design
  href: https://artifacts.apis.io/credorax/conventions/credorax-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/credorax-conventions.yml
- group: design
  href: https://artifacts.apis.io/credorax/conventions/credorax-conventions.yml
  title: ''
  type: Conventions
  url: conventions/credorax-conventions.yml
- group: auth
  href: https://artifacts.apis.io/credorax/authentication/credorax-authentication.yml
  title: ''
  type: Authentication
  url: authentication/credorax-authentication.yml
- group: design
  href: https://artifacts.apis.io/credorax/conformance/credorax-conformance.yml
  title: ''
  type: Conformance
  url: conformance/credorax-conformance.yml
- group: agent
  href: https://artifacts.apis.io/credorax/llms/credorax-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/credorax-llms.txt
- group: other
  href: https://artifacts.apis.io/credorax/a2a/credorax-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/credorax-a2a.yml
- group: auth
  href: https://artifacts.apis.io/credorax/well-known/credorax-status-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/credorax-status-security.txt
- group: auth
  href: https://artifacts.apis.io/credorax/well-known/credorax-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/credorax-help-security.txt
- group: agent
  href: https://artifacts.apis.io/credorax/well-known/credorax-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/credorax-well-known.yml
- group: other
  href: https://artifacts.apis.io/credorax/hosts/credorax-hosts.yml
  title: ''
  type: Hosts
  url: hosts/credorax-hosts.yml
- group: other
  href: https://artifacts.apis.io/credorax/vendors/credorax-vendors.yml
  title: ''
  type: Vendors
  url: vendors/credorax-vendors.yml
- group: build
  href: https://artifacts.apis.io/credorax/packages/credorax-packages.yml
  title: ''
  type: SDKs
  url: packages/credorax-packages.yml
- group: build
  href: https://artifacts.apis.io/credorax/packages/credorax-packages.yml
  title: ''
  type: Packages
  url: packages/credorax-packages.yml
- group: operate
  title: ''
  type: Support
  url: https://help.shift4.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.shift4.com
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.shift4.com/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://matterhorn-api.redocly.app/docs/api
- group: docs
  title: ''
  type: Documentation
  url: https://dev.shift4.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.shift4.com/apis/payments-platform-rest/openapi.md
- group: auth
  href: https://artifacts.apis.io/credorax/security/credorax-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/credorax-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.shift4.com
coverage:
  checked: '2026-10-11'
  detail: API reference page at https://dev.shift4.com/docs/api is a JavaScript‑rendered SPA with no machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://dev.shift4.com/docs/api
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-11'
description: Credorax, now part of Shift4, provides a unified payments and commerce technology platform. It offers integrated solutions for online payments, point‑of‑sale, mobile, and contactless technologies across industries such as food & beverage, hospitality, sports & entertainment, travel, and retail. The platform enables businesses to deliver seamless customer experiences, manage fraud prevention, and access analytics through a comprehensive API suite.
image: https://www.shift4.com/images/default-og-image2.jpg
json_schemas:
- name: PostChargesRequest
  property_count: 20
  slug: credorax-post-charges-request
- name: PostChargesResponse
  property_count: 43
  slug: credorax-post-charges-response
- name: PostCustomersCustomeridCardsResponse
  property_count: 23
  slug: credorax-post-customers-customerid-cards-response
- name: PostPlansResponse
  property_count: 13
  slug: credorax-post-plans-response
- name: PostTokensRequest
  property_count: 13
  slug: credorax-post-tokens-request
- name: PostTokensResponse
  property_count: 22
  slug: credorax-post-tokens-response
jsonld:
- class_count: 12
  name: Credorax Context
  property_count: 75
  slug: credorax-context
layout: provider
modified: '2026-10-11'
name: Credorax
nav: Providers
network: true
overview: 'Credorax is listed with 5 APIs on the [APIs.io](https://apis.io/) network, including Charges API, Customers API, Events API, and 2 more. Tagged areas include Company.


  The Credorax catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Credorax''s developer surface includes changelog, authentication, support, getting-started guide, documentation, API reference, and 20 more developer resources.'
random_paper: 16
rules:
- authorship: generated
  effective_rule_count: 55
  extends:
  - spectral:oas
  name: Credorax API Rules
  rule_count: 14
  severity_counts:
    error: 12
    hint: 0
    info: 1
    warn: 1
  slug: credorax-rules
score:
  band: thin
  composite: 33.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.44
      facet: regulatory
      mean: 15.1
      score: 18.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 33.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.98
  coverage:
    artifact_dirs: 19
    catalog_earned: 60.8
    catalog_earned_first_party: 0.0
    catalog_gap: 54.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 29.5
    developer_ergonomics: 51.2
    discoverability: 80.4
    operational_transparency: 38.1
  previous_composite: 33.0
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 6
      marker_coverage: 100.0
      total: 6
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/credorax/credorax-2026-11-03T125555.png
security:
- kind: authentication
  name: Credorax Authentication
  slug: credorax-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Credorax Domain Security
  slug: credorax-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: credorax
tags:
- Company
website: https://www.shift4.com
---
