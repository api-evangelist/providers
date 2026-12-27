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
  score: 15.1
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: APIs for shipping, tracking, address validation and e‑commerce services as documented on the Bring developer portal.
  name: Bring API
  slug: bring-api-2
- baseURL: http://api.bring.com
  baseurl_source: declared
  description: 'Bring API as documented publicly: 21 operations. Contract generated from the documentation by API Evangelist (2026-10-27); not the provider''s own document.'
  name: Bring API
  slug: bring-api
artifact_total: 13
common:
- group: design
  href: https://artifacts.apis.io/bring/rules/bring-rules.yml
  title: ''
  type: Spectral
  url: rules/bring-rules.yml
- group: design
  href: https://artifacts.apis.io/bring/json-ld/bring-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/bring-context.jsonld
- group: design
  href: https://artifacts.apis.io/bring/vocabulary/bring-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/bring-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/bring/data-model/bring-data-model.yml
  title: ''
  type: DataModel
  url: data-model/bring-data-model.yml
- group: auth
  href: https://artifacts.apis.io/bring/security/bring-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/bring-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/bring/authentication/bring-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bring-authentication.yml
- group: design
  href: https://artifacts.apis.io/bring/conformance/bring-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bring-conformance.yml
- group: auth
  href: https://artifacts.apis.io/bring/well-known/bring-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/bring-security.txt
- group: auth
  href: https://artifacts.apis.io/bring/well-known/bring-bring-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/bring-bring-security.txt
- group: auth
  href: https://artifacts.apis.io/bring/well-known/bring-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/bring-api-security.txt
- group: agent
  href: https://artifacts.apis.io/bring/well-known/bring-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bring-well-known.yml
- group: other
  href: https://artifacts.apis.io/bring/hosts/bring-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bring-hosts.yml
- group: other
  href: https://artifacts.apis.io/bring/vendors/bring-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bring-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://www.bring.com/resources/mybring/register-your-company
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/bring
- group: auth
  href: https://artifacts.apis.io/bring/security/bring-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/bring-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/bring/security/bring-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bring-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bring.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.bring.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.bring.com/api/
- group: operate
  title: ''
  type: Support
  url: https://www.bring.com/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bring.com/privacy-policy
- group: other
  href: https://artifacts.apis.io/bring/privacy/bring-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bring-privacy-policy.yml
coverage:
  checked: '2026-10-27'
  detail: Developer portal pages are rendered via JavaScript and no machine‑readable OpenAPI spec was found.
  evidence:
  - status: 200
    url: https://developer.bring.com/api/
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-27'
description: Bring is a Norwegian logistics company offering parcel, e‑commerce and shipping services across the Nordics. It provides a comprehensive set of APIs for developers to integrate shipping, tracking, address validation, customs handling, and e‑commerce checkout solutions. The APIs are documented on a dedicated developer portal and cover services such as Shipping Guide, Pickup Point, Address, Postal Code, Booking, Bulk Split, Customer Info, Customs, Tracking, Warehousing and more, enabling businesses to automate logistics and improve customer experience.
json_schemas:
- name: GetApiPickupOptionsResponse
  property_count: 7
  slug: bring-get-api-pickup-options-response
- name: GetPickupApiPickupOptionsResponse
  property_count: 7
  slug: bring-get-pickup-api-pickup-options-response
- name: PostApiCreateRequest
  property_count: 15
  slug: bring-post-api-create-request
- name: PostApiCreateResponse
  property_count: 5
  slug: bring-post-api-create-response
- name: PostPickupApiCreateRequest
  property_count: 15
  slug: bring-post-pickup-api-create-request
- name: PostPickupApiCreateResponse
  property_count: 5
  slug: bring-post-pickup-api-create-response
jsonld:
- class_count: 25
  name: Bring Context
  property_count: 40
  slug: bring-context
layout: provider
modified: '2026-10-27'
name: Bring
nav: Providers
network: true
overview: 'Bring is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Logistics, Shipping, E-Commerce, and Norway.


  The Bring catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Bring''s developer surface includes authentication, signup flow, documentation, getting-started guide, support, and 18 more developer resources.'
random_paper: 10
rules:
- authorship: generated
  effective_rule_count: 53
  extends:
  - spectral:oas
  name: Bring API Rules
  rule_count: 12
  severity_counts:
    error: 10
    hint: 0
    info: 1
    warn: 1
  slug: bring-rules
score:
  band: thin
  composite: 31.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.82
      facet: regulatory
      mean: 15.1
      score: 27.2
      weight: 0.15
    base: 29.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.5
  coverage:
    artifact_dirs: 19
    catalog_earned: 50.8
    catalog_earned_first_party: 0.0
    catalog_gap: 64.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 22.0
    contract_quality: 30.1
    developer_ergonomics: 37.2
    discoverability: 55.4
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - norway
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 31.5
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
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bring/bring-2026-11-03T122641.png
security:
- kind: authentication
  name: Bring Authentication
  slug: bring-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Bring Domain Security
  slug: bring-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Bring Vulnerability Disclosure
  slug: bring-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: bring
tags:
- Logistics
- Shipping
- E-Commerce
- Norway
website: https://bring.com/
---
