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
    event_surface_described: verified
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
  score: 16.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Poster POS provides a web API for accessing account information, orders, products, and integration capabilities as described in the developer documentation.
  name: Poster POS API
  slug: poster-pos-api
artifact_total: 12
asyncapis:
- description: ''
  name: Joinposter Com Webhooks
  slug: joinposter-com-webhooks
common:
- group: other
  href: https://artifacts.apis.io/joinposter-com/capabilities/joinposter-com-capability-edges.yml
  title: Poster POS Business Capability Map
  type: CapabilityMap
  url: capabilities/joinposter-com-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/joinposter-com/plans/joinposter-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/joinposter-com-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/joinposter-com/hosts/joinposter-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/joinposter-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/joinposter-com/vendors/joinposter-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/joinposter-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/joinposter-com/packages/joinposter-com-packages.yml
  title: ''
  type: SDKs
  url: packages/joinposter-com-packages.yml
- group: build
  href: https://artifacts.apis.io/joinposter-com/packages/joinposter-com-packages.yml
  title: ''
  type: Packages
  url: packages/joinposter-com-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://joinposter.com/en/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://joinposter.com/en/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://joinposter.com/en/pricing
- group: start
  title: ''
  type: Login
  url: https://joinposter.com/en/login
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dev.joinposter.com/en
- group: company
  title: ''
  type: Blog
  url: https://joinposter.com/en/blog
- group: docs
  title: ''
  type: Documentation
  url: https://dev.joinposter.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/joinposter
- group: auth
  href: https://artifacts.apis.io/joinposter-com/security/joinposter-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/joinposter-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://joinposter.com/
coverage:
  checked: '2026-11-17'
  detail: Developer portal provides documentation but no machine‑readable OpenAPI/AsyncAPI/GraphQL spec was found.
  evidence:
  - status: 200
    url: https://dev.joinposter.com/en
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-16'
description: Poster POS provides a cloud‑based point‑of‑sale (POS) system for iPad and Android devices, targeting restaurants, cafes, bars, and retail shops. The platform offers order and payment processing, inventory management, staff access controls, analytics, and a marketplace of add‑on applications. It supports multiple business types from quick‑service eateries to full‑service restaurants, delivering a unified interface for sales, kitchen display, and customer engagement.
image: https://joinposter.com/i/site/index/hardware-family.png
json_schemas:
- name: GetApiClientsGetgroupsResponse
  property_count: 9
  slug: joinposter-com-get-api-clients-getgroups-response
- name: GetApiFinanceGetreportResponse
  property_count: 20
  slug: joinposter-com-get-api-finance-getreport-response
- name: GetApiMenuGetcategoryResponse
  property_count: 20
  slug: joinposter-com-get-api-menu-getcategory-response
- name: GetApiStorageGetwasteResponse
  property_count: 22
  slug: joinposter-com-get-api-storage-getwaste-response
- name: GetApiStorageGetwastesResponse
  property_count: 10
  slug: joinposter-com-get-api-storage-getwastes-response
- name: PostApiV2AuthManageResponse
  property_count: 5
  slug: joinposter-com-post-api-v2-auth-manage-response
jsonld:
- class_count: 20
  name: Joinposter Com Context
  property_count: 63
  slug: joinposter-com-context
layout: provider
modified: '2026-11-16'
name: Poster POS
nav: Providers
network: true
overview: 'Poster POS is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Point-of-Sale, Restaurant, Retail, and Cloud.


  The Poster POS catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Poster POS''s developer surface includes pricing, engineering blog, documentation, and 13 more developer resources.'
plans:
- name: Poster POS Plans Pricing
  plan_count: 3
  slug: joinposter-com-plans-pricing
random_paper: 25
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: Poster POS API Rules
  rule_count: 39
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 1
  slug: joinposter-com-rules
score:
  band: thin
  composite: 35.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 35.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.82
  coverage:
    artifact_dirs: 22
    catalog_earned: 59.5
    catalog_earned_first_party: 12.0
    catalog_gap: 55.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 38.0
    developer_ergonomics: 27.9
    discoverability: 57.1
    operational_transparency: 4.8
  previous_composite: 35.8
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
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/joinposter-com/joinposter-com-2026-12-08T221947.png
security:
- kind: domain-security
  name: Poster POS Domain Security
  slug: joinposter-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: joinposter-com
tags:
- Company
- Point-of-Sale
- Restaurant
- Retail
- Cloud
website: https://joinposter.com/
---
