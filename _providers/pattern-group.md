---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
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
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Public API for managing 3PL business, inventory, orders, etc.
  name: Pattern Public API
  slug: pattern-public-api
- baseURL: https://api.pattern.com
  baseurl_source: declared
  description: Pattern API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-14); not the provider's own document.
  name: Pattern API
  slug: pattern-group-api
artifact_total: 13
common:
- group: design
  href: https://artifacts.apis.io/pattern-group/rules/pattern-group-rules.yml
  title: ''
  type: Spectral
  url: rules/pattern-group-rules.yml
- group: design
  href: https://artifacts.apis.io/pattern-group/json-ld/pattern-group-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/pattern-group-context.jsonld
- group: design
  href: https://artifacts.apis.io/pattern-group/vocabulary/pattern-group-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/pattern-group-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/pattern-group/data-model/pattern-group-data-model.yml
  title: ''
  type: DataModel
  url: data-model/pattern-group-data-model.yml
- group: operate
  href: https://artifacts.apis.io/pattern-group/changelog/pattern-group-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/pattern-group-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.pattern.com/
- group: auth
  href: https://artifacts.apis.io/pattern-group/authentication/pattern-group-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pattern-group-authentication.yml
- group: design
  href: https://artifacts.apis.io/pattern-group/conformance/pattern-group-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pattern-group-conformance.yml
- group: agent
  href: https://artifacts.apis.io/pattern-group/llms/pattern-group-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pattern-group-llms.txt
- group: agent
  href: https://artifacts.apis.io/pattern-group/well-known/pattern-group-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pattern-group-well-known.yml
- group: other
  href: https://artifacts.apis.io/pattern-group/hosts/pattern-group-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pattern-group-hosts.yml
- group: other
  href: https://artifacts.apis.io/pattern-group/vendors/pattern-group-vendors.yml
  title: ''
  type: Vendors
  url: vendors/pattern-group-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.pattern.com/about/newsroom
- group: start
  title: ''
  type: Login
  url: https://www.pattern.com/login
- group: other
  title: ''
  type: Leadership
  url: https://www.pattern.com/about/leadership
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.pattern.com
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.pattern.com/whats-new
- group: company
  title: ''
  type: Blog
  url: https://www.pattern.com/resources/blog
- group: docs
  title: ''
  type: Documentation
  url: https://apidocs.pattern.com/
- group: auth
  href: https://artifacts.apis.io/pattern-group/security/pattern-group-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/pattern-group-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/pattern-group/security/pattern-group-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pattern-group-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.pattern.com
- group: commercial
  title: ''
  type: DeveloperTerms
  url: https://www.pattern.com/legal/developer-terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.pattern.com/legal/privacy-policy
- group: commercial
  title: ''
  type: TermsOfUse
  url: https://www.pattern.com/legal/terms-of-use
- group: auth
  title: ''
  type: Security
  url: https://www.pattern.com/legal/security
created: '2026-12-14'
description: Pattern is the world’s leading ecommerce accelerator, offering an AI‑driven platform that helps online merchants maximize marketplace performance. The solution provides tools for product information management, fulfillment, advertising, and analytics, enabling brands to scale globally across multiple channels. Pattern’s services include marketplace acceleration, social commerce integration, and a suite of optimization features designed for B2B and B2C retailers.
image: https://assets.pattern.com/KQExwy7tkAXu0W12apwij
json_schemas:
- name: GetV1CatalogItemsResponse
  property_count: 12
  slug: pattern-group-get-v1-catalog-items-response
- name: GetV1InventoryAdjustmentsResponse
  property_count: 17
  slug: pattern-group-get-v1-inventory-adjustments-response
- name: GetV1InventoryResponse
  property_count: 16
  slug: pattern-group-get-v1-inventory-response
- name: PostHubV1OrdersRequest
  property_count: 1
  slug: pattern-group-post-hub-v1-orders-request
- name: PostV1InventoryRequestsRequest
  property_count: 13
  slug: pattern-group-post-v1-inventory-requests-request
- name: PostV1OrdersRequest
  property_count: 39
  slug: pattern-group-post-v1-orders-request
jsonld:
- class_count: 45
  name: Pattern Group Context
  property_count: 137
  slug: pattern-group-context
layout: provider
modified: '2026-12-14'
name: Pattern
nav: Providers
network: true
overview: 'Pattern is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include E-Commerce, Platform, Acceleration, Marketplace, and Social Commerce.


  The Pattern catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Pattern''s developer surface includes changelog, authentication, engineering blog, documentation, and 22 more developer resources.'
random_paper: 8
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: Pattern API Rules
  rule_count: 47
  severity_counts:
    error: 41
    hint: 0
    info: 3
    warn: 3
  slug: pattern-group-rules
score:
  band: thin
  composite: 37.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.52
      facet: regulatory
      mean: 15.1
      score: 31.9
      weight: 0.15
    base: 34.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.17
  coverage:
    artifact_dirs: 19
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 22.0
    contract_quality: 30.1
    developer_ergonomics: 32.6
    discoverability: 67.9
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 37.2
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
    score: 31.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Pattern Authentication
  slug: pattern-group-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Pattern Domain Security
  slug: pattern-group-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Pattern Trust Center
  slug: pattern-group-trust-center
  summary_line: SOC 2, ISO 27001
slug: pattern-group
tags:
- E-Commerce
- Platform
- Acceleration
- Marketplace
- Social Commerce
- Company
website: https://www.pattern.com
---
